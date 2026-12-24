# Ridership by Line and Route

This report splits each line's ridership by route.
Line ridership is everyone on a train over any part of the line's track, including riders just passing through.
A rider's trip counts once for each line and route, even if it rides them more than once.
A line with express tracks also has separate rows for its `local` and `express` tracks.
A route with an express variant (![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg) ![7](/src/mta_od_data/bullets/7.svg) ![F](/src/mta_od_data/bullets/F.svg)) has three rows: for example, `5` counts all its riders, `5L` those on local trains, and `5X` those on express trains.

The figures are averages per weekday, including fare evaders, over 103 weekdays from 2025-08-19 to 2025-12-22.
The MTA's origin-destination (OD) data estimates how many riders travel between each pair of stations, and `mta-od-data raptor assign-range` works out which trains they take.
The Aug-Dec 2025 column shows the riders in the OD data for these dates, without scaling.
The 2019 column scales the OD data for these dates to match the station entries counted in 2019.

- Peak Hour: the hour with the most riders joining the line, by the Aug-Dec 2025 figures. It is labeled with the time it starts. Riders join a line by getting on a train there, or by already being on board when the train enters the line's track.
- Riders in Peak Hour: the riders who join in that hour.

Produced by `mta-od-data ridership --by line --by route --markdown-out src/mta_od_data/ridership/by_line_and_route.md`.

## Table

<details>
<summary>Table</summary>

| Line | Route | Aug-Dec 2025 | 2019 | Peak Hour | Riders in Peak Hour, Aug-Dec 2025 |
| --- | --- | ---: | ---: | --- | ---: |
| 4 Av | ![R](/src/mta_od_data/bullets/R.svg) | 145,863 | 180,597 | 8:00 AM | 14,769 |
| 4 Av | ![N](/src/mta_od_data/bullets/N.svg) | 92,617 | 105,584 | 8:00 AM | 7,578 |
| 4 Av | ![D](/src/mta_od_data/bullets/D.svg) | 77,095 | 99,495 | 5:00 PM | 6,781 |
| 4 Av | ![W](/src/mta_od_data/bullets/W.svg) | 1,643 | 1,991 | 7:00 AM | 838 |
| 4 Av express | ![N](/src/mta_od_data/bullets/N.svg) | 81,988 | 93,458 | 8:00 AM | 7,578 |
| 4 Av express | ![D](/src/mta_od_data/bullets/D.svg) | 65,710 | 85,043 | 5:00 PM | 6,781 |
| 4 Av local | ![R](/src/mta_od_data/bullets/R.svg) | 112,819 | 139,265 | 5:00 PM | 11,346 |
| 4 Av local | ![N](/src/mta_od_data/bullets/N.svg) | 12,128 | 13,776 | 5:00 AM | 1,991 |
| 4 Av local | ![D](/src/mta_od_data/bullets/D.svg) | 9,606 | 12,176 | 5:00 AM | 1,855 |
| 4 Av local | ![W](/src/mta_od_data/bullets/W.svg) | 1,159 | 1,374 | 7:00 AM | 505 |
| 42 St Shuttle | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 50,989 | 68,435 | 5:00 PM | 5,733 |
| 53 St | ![E](/src/mta_od_data/bullets/E.svg) | 252,946 | 329,283 | 5:00 PM | 26,244 |
| 53 St | ![M](/src/mta_od_data/bullets/M.svg) | 45,919 | 62,196 | 8:00 AM | 4,360 |
| 53 St | ![F](/src/mta_od_data/bullets/F.svg) | 38,198 | 49,923 | 5:00 PM | 4,024 |
| 53 St | ![F local](/src/mta_od_data/bullets/FL.svg) | 37,928 | 49,567 | 5:00 PM | 3,951 |
| 53 St | ![FX](/src/mta_od_data/bullets/FX.svg) | 270 | 355 | 8:00 AM | 104 |
| 6 Av | ![F](/src/mta_od_data/bullets/F.svg) | 349,439 | 445,177 | 5:00 PM | 35,643 |
| 6 Av | ![F local](/src/mta_od_data/bullets/FL.svg) | 344,780 | 439,129 | 5:00 PM | 33,304 |
| 6 Av | ![D](/src/mta_od_data/bullets/D.svg) | 189,066 | 258,081 | 5:00 PM | 18,057 |
| 6 Av | ![B](/src/mta_od_data/bullets/B.svg) | 155,858 | 203,924 | 5:00 PM | 17,818 |
| 6 Av | ![M](/src/mta_od_data/bullets/M.svg) | 122,938 | 165,740 | 5:00 PM | 12,594 |
| 6 Av | ![FX](/src/mta_od_data/bullets/FX.svg) | 4,659 | 6,048 | 5:00 PM | 2,339 |
| 6 Av express | ![D](/src/mta_od_data/bullets/D.svg) | 141,600 | 193,568 | 5:00 PM | 13,793 |
| 6 Av express | ![B](/src/mta_od_data/bullets/B.svg) | 116,824 | 154,120 | 5:00 PM | 13,615 |
| 6 Av local | ![F](/src/mta_od_data/bullets/F.svg) | 240,797 | 310,465 | 5:00 PM | 24,666 |
| 6 Av local | ![F local](/src/mta_od_data/bullets/FL.svg) | 237,700 | 306,383 | 5:00 PM | 22,848 |
| 6 Av local | ![M](/src/mta_od_data/bullets/M.svg) | 95,584 | 129,603 | 5:00 PM | 10,331 |
| 6 Av local | ![FX](/src/mta_od_data/bullets/FX.svg) | 3,097 | 4,082 | 5:00 PM | 1,818 |
| 63 St | ![F](/src/mta_od_data/bullets/F.svg) | 154,658 | 198,071 | 5:00 PM | 14,293 |
| 63 St | ![F local](/src/mta_od_data/bullets/FL.svg) | 153,726 | 196,864 | 5:00 PM | 13,936 |
| 63 St | ![Q](/src/mta_od_data/bullets/Q.svg) | 104,428 | 136,757 | 8:00 AM | 10,346 |
| 63 St | ![M](/src/mta_od_data/bullets/M.svg) | 17,937 | 23,230 | 5:00 PM | 1,679 |
| 63 St | ![N](/src/mta_od_data/bullets/N.svg) | 4,252 | 5,546 | 4:00 PM | 1,527 |
| 63 St | ![FX](/src/mta_od_data/bullets/FX.svg) | 951 | 1,234 | 8:00 AM | 362 |
| 63 St | ![R](/src/mta_od_data/bullets/R.svg) | 464 | 606 | 7:00 AM | 464 |
| 8 Av | ![A](/src/mta_od_data/bullets/A.svg) | 347,278 | 478,256 | 5:00 PM | 36,646 |
| 8 Av | ![C](/src/mta_od_data/bullets/C.svg) | 186,371 | 240,865 | 6:00 PM | 15,246 |
| 8 Av | ![E](/src/mta_od_data/bullets/E.svg) | 185,744 | 243,250 | 5:00 PM | 19,532 |
| 8 Av | ![D](/src/mta_od_data/bullets/D.svg) | 86,216 | 129,040 | 4:00 PM | 6,493 |
| 8 Av | ![B](/src/mta_od_data/bullets/B.svg) | 75,616 | 97,879 | 5:00 PM | 9,173 |
| 8 Av express | ![A](/src/mta_od_data/bullets/A.svg) | 271,615 | 369,998 | 5:00 PM | 29,156 |
| 8 Av express | ![D](/src/mta_od_data/bullets/D.svg) | 86,216 | 129,040 | 4:00 PM | 6,493 |
| 8 Av local | ![E](/src/mta_od_data/bullets/E.svg) | 184,849 | 241,836 | 5:00 PM | 19,422 |
| 8 Av local | ![C](/src/mta_od_data/bullets/C.svg) | 154,694 | 197,711 | 6:00 PM | 13,044 |
| 8 Av local | ![B](/src/mta_od_data/bullets/B.svg) | 75,616 | 97,879 | 5:00 PM | 9,173 |
| 8 Av local | ![A](/src/mta_od_data/bullets/A.svg) | 21,510 | 28,310 | 11:00 PM | 9,938 |
| Astoria | ![N](/src/mta_od_data/bullets/N.svg) | 54,840 | 63,816 | 5:00 PM | 5,582 |
| Astoria | ![W](/src/mta_od_data/bullets/W.svg) | 46,184 | 54,406 | 8:00 AM | 5,377 |
| Brighton | ![Q](/src/mta_od_data/bullets/Q.svg) | 154,001 | 202,810 | 8:00 AM | 13,287 |
| Brighton | ![B](/src/mta_od_data/bullets/B.svg) | 86,907 | 118,556 | 8:00 AM | 9,137 |
| Brighton express | ![B](/src/mta_od_data/bullets/B.svg) | 66,519 | 92,436 | 8:00 AM | 7,134 |
| Brighton local | ![Q](/src/mta_od_data/bullets/Q.svg) | 108,121 | 143,263 | 8:00 AM | 9,743 |
| Broadway | ![R](/src/mta_od_data/bullets/R.svg) | 230,727 | 311,930 | 5:00 PM | 24,228 |
| Broadway | ![Q](/src/mta_od_data/bullets/Q.svg) | 225,574 | 297,996 | 5:00 PM | 22,553 |
| Broadway | ![N](/src/mta_od_data/bullets/N.svg) | 200,573 | 249,134 | 5:00 PM | 19,337 |
| Broadway | ![W](/src/mta_od_data/bullets/W.svg) | 138,800 | 181,846 | 5:00 PM | 14,023 |
| Broadway express | ![Q](/src/mta_od_data/bullets/Q.svg) | 220,012 | 290,700 | 5:00 PM | 22,553 |
| Broadway express | ![N](/src/mta_od_data/bullets/N.svg) | 109,083 | 134,414 | 4:00 PM | 12,514 |
| Broadway local | ![R](/src/mta_od_data/bullets/R.svg) | 151,897 | 207,496 | 5:00 PM | 15,934 |
| Broadway local | ![N](/src/mta_od_data/bullets/N.svg) | 120,205 | 148,202 | 5:00 PM | 10,844 |
| Broadway local | ![W](/src/mta_od_data/bullets/W.svg) | 116,381 | 154,550 | 5:00 PM | 11,609 |
| Broadway local | ![Q](/src/mta_od_data/bullets/Q.svg) | 11,385 | 14,719 | 12:00 AM | 4,151 |
| Broadway-7 Av | ![1](/src/mta_od_data/bullets/1.svg) | 519,231 | 688,297 | 5:00 PM | 52,240 |
| Broadway-7 Av | ![2](/src/mta_od_data/bullets/2.svg) | 236,333 | 326,587 | 5:00 PM | 22,827 |
| Broadway-7 Av | ![3](/src/mta_od_data/bullets/3.svg) | 183,102 | 252,616 | 5:00 PM | 19,591 |
| Broadway-7 Av express | ![2](/src/mta_od_data/bullets/2.svg) | 209,068 | 289,067 | 5:00 PM | 20,373 |
| Broadway-7 Av express | ![3](/src/mta_od_data/bullets/3.svg) | 162,581 | 223,793 | 5:00 PM | 17,238 |
| Broadway-7 Av local | ![1](/src/mta_od_data/bullets/1.svg) | 390,049 | 516,861 | 5:00 PM | 38,217 |
| Broadway-7 Av local | ![2](/src/mta_od_data/bullets/2.svg) | 6,722 | 9,266 | 1:00 AM | 2,048 |
| Canarsie | ![L](/src/mta_od_data/bullets/L.svg) | 381,183 | 431,024 | 5:00 PM | 35,914 |
| Concourse | ![D](/src/mta_od_data/bullets/D.svg) | 79,273 | 127,219 | 3:00 PM | 6,134 |
| Concourse | ![B](/src/mta_od_data/bullets/B.svg) | 34,206 | 52,544 | 5:00 PM | 4,909 |
| Concourse express | ![D](/src/mta_od_data/bullets/D.svg) | 14,703 | 24,695 | 7:00 AM | 3,208 |
| Concourse express | ![B](/src/mta_od_data/bullets/B.svg) | 43 | 80 | 9:00 AM | 43 |
| Concourse local | ![D](/src/mta_od_data/bullets/D.svg) | 71,942 | 114,828 | 3:00 PM | 6,117 |
| Concourse local | ![B](/src/mta_od_data/bullets/B.svg) | 34,205 | 52,541 | 5:00 PM | 4,909 |
| Crosstown | ![G](/src/mta_od_data/bullets/G.svg) | 132,532 | 153,881 | 5:00 PM | 12,272 |
| Culver | ![F](/src/mta_od_data/bullets/F.svg) | 114,595 | 147,816 | 8:00 AM | 11,720 |
| Culver | ![F local](/src/mta_od_data/bullets/FL.svg) | 112,214 | 144,626 | 8:00 AM | 11,720 |
| Culver | ![G](/src/mta_od_data/bullets/G.svg) | 46,853 | 55,471 | 5:00 PM | 4,181 |
| Culver | ![FX](/src/mta_od_data/bullets/FX.svg) | 2,600 | 3,482 | 7:00 AM | 1,567 |
| Culver express | ![F](/src/mta_od_data/bullets/F.svg) | 2,357 | 3,162 | 7:00 AM | 1,382 |
| Culver express | ![FX](/src/mta_od_data/bullets/FX.svg) | 2,357 | 3,162 | 7:00 AM | 1,382 |
| Culver local | ![F](/src/mta_od_data/bullets/F.svg) | 110,898 | 143,022 | 8:00 AM | 11,468 |
| Culver local | ![F local](/src/mta_od_data/bullets/FL.svg) | 109,371 | 140,951 | 8:00 AM | 11,468 |
| Culver local | ![G](/src/mta_od_data/bullets/G.svg) | 38,364 | 45,600 | 8:00 AM | 3,459 |
| Culver local | ![FX](/src/mta_od_data/bullets/FX.svg) | 1,545 | 2,096 | 7:00 AM | 967 |
| Dyre Av | ![5](/src/mta_od_data/bullets/5.svg) | 25,099 | 37,996 | 7:00 AM | 2,769 |
| Eastern Pkwy | ![3](/src/mta_od_data/bullets/3.svg) | 95,445 | 131,338 | 8:00 AM | 9,584 |
| Eastern Pkwy | ![2](/src/mta_od_data/bullets/2.svg) | 87,005 | 113,711 | 8:00 AM | 8,656 |
| Eastern Pkwy | ![4](/src/mta_od_data/bullets/4.svg) | 81,372 | 110,696 | 7:00 AM | 7,011 |
| Eastern Pkwy | ![5](/src/mta_od_data/bullets/5.svg) | 75,343 | 99,478 | 8:00 AM | 7,989 |
| Eastern Pkwy express | ![4](/src/mta_od_data/bullets/4.svg) | 77,844 | 105,900 | 7:00 AM | 6,987 |
| Eastern Pkwy express | ![5](/src/mta_od_data/bullets/5.svg) | 70,623 | 93,309 | 8:00 AM | 7,879 |
| Eastern Pkwy local | ![3](/src/mta_od_data/bullets/3.svg) | 70,847 | 96,945 | 8:00 AM | 6,642 |
| Eastern Pkwy local | ![2](/src/mta_od_data/bullets/2.svg) | 65,607 | 85,147 | 5:00 PM | 5,978 |
| Eastern Pkwy local | ![4](/src/mta_od_data/bullets/4.svg) | 8,100 | 11,115 | 5:00 AM | 1,893 |
| Eastern Pkwy local | ![5](/src/mta_od_data/bullets/5.svg) | 177 | 253 | 5:00 AM | 162 |
| Far Rockaway branch | ![A](/src/mta_od_data/bullets/A.svg) | 16,535 | 34,093 | 7:00 AM | 1,570 |
| Flushing | ![7](/src/mta_od_data/bullets/7.svg) | 517,961 | 600,431 | 5:00 PM | 51,040 |
| Flushing | ![7 local](/src/mta_od_data/bullets/7L.svg) | 422,186 | 489,990 | 5:00 PM | 34,909 |
| Flushing | ![7X](/src/mta_od_data/bullets/7X.svg) | 100,022 | 115,586 | 5:00 PM | 16,131 |
| Flushing express | ![7](/src/mta_od_data/bullets/7.svg) | 41,382 | 46,733 | 5:00 PM | 7,108 |
| Flushing express | ![7X](/src/mta_od_data/bullets/7X.svg) | 41,382 | 46,733 | 5:00 PM | 7,108 |
| Flushing local | ![7](/src/mta_od_data/bullets/7.svg) | 251,041 | 281,670 | 5:00 PM | 20,999 |
| Flushing local | ![7 local](/src/mta_od_data/bullets/7L.svg) | 232,204 | 260,308 | 4:00 PM | 17,269 |
| Flushing local | ![7X](/src/mta_od_data/bullets/7X.svg) | 19,628 | 22,264 | 5:00 PM | 4,961 |
| Franklin Av Shuttle | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 13,195 | 17,593 | 8:00 AM | 1,165 |
| Fulton St | ![A](/src/mta_od_data/bullets/A.svg) | 172,567 | 242,463 | 5:00 PM | 16,159 |
| Fulton St | ![C](/src/mta_od_data/bullets/C.svg) | 88,907 | 116,292 | 5:00 PM | 7,981 |
| Fulton St express | ![A](/src/mta_od_data/bullets/A.svg) | 136,095 | 193,611 | 5:00 PM | 13,666 |
| Fulton St local | ![C](/src/mta_od_data/bullets/C.svg) | 77,400 | 102,065 | 5:00 PM | 6,959 |
| Fulton St local | ![A](/src/mta_od_data/bullets/A.svg) | 14,226 | 19,702 | 11:00 PM | 3,821 |
| Hillside Av | ![F](/src/mta_od_data/bullets/F.svg) | 55,512 | 77,145 | 5:00 PM | 4,801 |
| Hillside Av | ![F local](/src/mta_od_data/bullets/FL.svg) | 55,148 | 76,655 | 5:00 PM | 4,731 |
| Hillside Av | ![E](/src/mta_od_data/bullets/E.svg) | 2,331 | 3,347 | 7:00 AM | 910 |
| Hillside Av | ![FX](/src/mta_od_data/bullets/FX.svg) | 365 | 490 | 8:00 AM | 151 |
| Hillside Av express | ![E](/src/mta_od_data/bullets/E.svg) | 2,173 | 3,127 | 7:00 AM | 910 |
| Hillside Av local | ![F](/src/mta_od_data/bullets/F.svg) | 55,512 | 77,145 | 5:00 PM | 4,801 |
| Hillside Av local | ![F local](/src/mta_od_data/bullets/FL.svg) | 55,148 | 76,655 | 5:00 PM | 4,731 |
| Hillside Av local | ![FX](/src/mta_od_data/bullets/FX.svg) | 365 | 490 | 8:00 AM | 151 |
| Hillside Av local | ![E](/src/mta_od_data/bullets/E.svg) | 158 | 220 | 8:00 PM | 158 |
| Jamaica | ![J](/src/mta_od_data/bullets/J.svg) | 130,589 | 176,749 | 4:00 PM | 10,449 |
| Jamaica | ![M](/src/mta_od_data/bullets/M.svg) | 56,270 | 75,272 | 8:00 AM | 5,694 |
| Jamaica | ![Z](/src/mta_od_data/bullets/Z.svg) | 8,967 | 12,151 | 5:00 PM | 3,357 |
| Jamaica express | ![J](/src/mta_od_data/bullets/J.svg) | 22,994 | 31,489 | 9:00 AM | 3,025 |
| Jamaica express | ![Z](/src/mta_od_data/bullets/Z.svg) | 3,965 | 5,433 | 8:00 AM | 1,824 |
| Jamaica local | ![J](/src/mta_od_data/bullets/J.svg) | 66,841 | 90,588 | 4:00 PM | 5,168 |
| Jamaica local | ![M](/src/mta_od_data/bullets/M.svg) | 49,090 | 65,153 | 8:00 AM | 5,002 |
| Jamaica local | ![Z](/src/mta_od_data/bullets/Z.svg) | 4,248 | 5,838 | 8:00 AM | 1,523 |
| Jerome Av | ![4](/src/mta_od_data/bullets/4.svg) | 156,260 | 222,409 | 4:00 PM | 12,780 |
| Jerome Av express | ![4](/src/mta_od_data/bullets/4.svg) | 387 | 572 | 10:00 AM | 142 |
| Jerome Av local | ![4](/src/mta_od_data/bullets/4.svg) | 156,251 | 222,396 | 4:00 PM | 12,780 |
| Lefferts branch | ![A](/src/mta_od_data/bullets/A.svg) | 16,087 | 24,484 | 7:00 AM | 1,668 |
| Lenox Av | ![2](/src/mta_od_data/bullets/2.svg) | 95,461 | 140,593 | 8:00 AM | 8,277 |
| Lenox Av | ![3](/src/mta_od_data/bullets/3.svg) | 32,748 | 48,226 | 8:00 AM | 2,997 |
| Lexington Av | ![6](/src/mta_od_data/bullets/6.svg) | 483,939 | 632,889 | 5:00 PM | 46,320 |
| Lexington Av | ![6 local](/src/mta_od_data/bullets/6L.svg) | 365,241 | 475,504 | 5:00 PM | 31,994 |
| Lexington Av | ![4](/src/mta_od_data/bullets/4.svg) | 337,511 | 460,355 | 5:00 PM | 31,021 |
| Lexington Av | ![5](/src/mta_od_data/bullets/5.svg) | 244,779 | 334,325 | 8:00 AM | 25,982 |
| Lexington Av | ![6X](/src/mta_od_data/bullets/6X.svg) | 119,273 | 158,124 | 5:00 PM | 14,326 |
| Lexington Av express | ![4](/src/mta_od_data/bullets/4.svg) | 280,060 | 376,799 | 5:00 PM | 25,660 |
| Lexington Av express | ![5](/src/mta_od_data/bullets/5.svg) | 210,983 | 284,556 | 5:00 PM | 22,720 |
| Lexington Av local | ![6](/src/mta_od_data/bullets/6.svg) | 483,939 | 632,889 | 5:00 PM | 46,320 |
| Lexington Av local | ![6 local](/src/mta_od_data/bullets/6L.svg) | 365,241 | 475,504 | 5:00 PM | 31,994 |
| Lexington Av local | ![6X](/src/mta_od_data/bullets/6X.svg) | 119,273 | 158,124 | 5:00 PM | 14,326 |
| Lexington Av local | ![4](/src/mta_od_data/bullets/4.svg) | 7,258 | 9,686 | 5:00 AM | 1,521 |
| Lower Culver | ![F](/src/mta_od_data/bullets/F.svg) | 39,669 | 53,959 | 7:00 AM | 4,120 |
| Lower Culver | ![F local](/src/mta_od_data/bullets/FL.svg) | 38,078 | 51,804 | 8:00 AM | 3,947 |
| Lower Culver | ![FX](/src/mta_od_data/bullets/FX.svg) | 1,591 | 2,155 | 7:00 AM | 996 |
| Lower Culver local | ![F](/src/mta_od_data/bullets/F.svg) | 36,780 | 50,224 | 7:00 AM | 3,859 |
| Lower Culver local | ![F local](/src/mta_od_data/bullets/FL.svg) | 35,235 | 48,129 | 8:00 AM | 3,694 |
| Lower Culver local | ![FX](/src/mta_od_data/bullets/FX.svg) | 1,545 | 2,096 | 7:00 AM | 967 |
| Manhattan Bridge | ![Q](/src/mta_od_data/bullets/Q.svg) | 103,526 | 135,420 | 8:00 AM | 10,279 |
| Manhattan Bridge | ![N](/src/mta_od_data/bullets/N.svg) | 69,832 | 82,570 | 5:00 PM | 7,202 |
| Manhattan Bridge | ![D](/src/mta_od_data/bullets/D.svg) | 60,072 | 77,133 | 5:00 PM | 5,434 |
| Manhattan Bridge | ![B](/src/mta_od_data/bullets/B.svg) | 56,701 | 75,289 | 5:00 PM | 6,200 |
| Myrtle Av | ![M](/src/mta_od_data/bullets/M.svg) | 47,955 | 60,366 | 8:00 AM | 4,214 |
| Nassau St | ![J](/src/mta_od_data/bullets/J.svg) | 59,235 | 82,255 | 4:00 PM | 4,519 |
| Nassau St | ![Z](/src/mta_od_data/bullets/Z.svg) | 4,531 | 6,395 | 8:00 AM | 2,401 |
| Nostrand Av | ![5](/src/mta_od_data/bullets/5.svg) | 43,841 | 56,578 | 7:00 AM | 4,852 |
| Nostrand Av | ![2](/src/mta_od_data/bullets/2.svg) | 39,798 | 51,280 | 8:00 AM | 3,389 |
| Pelham | ![6](/src/mta_od_data/bullets/6.svg) | 126,272 | 183,651 | 7:00 AM | 13,391 |
| Pelham | ![6 local](/src/mta_od_data/bullets/6L.svg) | 90,162 | 129,097 | 7:00 AM | 7,364 |
| Pelham | ![6X](/src/mta_od_data/bullets/6X.svg) | 40,943 | 61,414 | 7:00 AM | 6,026 |
| Pelham express | ![6](/src/mta_od_data/bullets/6.svg) | 36,419 | 54,716 | 7:00 AM | 5,318 |
| Pelham express | ![6X](/src/mta_od_data/bullets/6X.svg) | 36,373 | 54,641 | 7:00 AM | 5,318 |
| Pelham express | ![6 local](/src/mta_od_data/bullets/6L.svg) | 47 | 75 | 9:00 PM | 35 |
| Pelham local | ![6](/src/mta_od_data/bullets/6.svg) | 80,706 | 115,713 | 7:00 AM | 6,526 |
| Pelham local | ![6 local](/src/mta_od_data/bullets/6L.svg) | 80,706 | 115,713 | 7:00 AM | 6,526 |
| Queens Blvd | ![E](/src/mta_od_data/bullets/E.svg) | 226,280 | 280,873 | 5:00 PM | 20,585 |
| Queens Blvd | ![F](/src/mta_od_data/bullets/F.svg) | 188,014 | 242,898 | 5:00 PM | 17,104 |
| Queens Blvd | ![F local](/src/mta_od_data/bullets/FL.svg) | 186,973 | 241,561 | 5:00 PM | 16,836 |
| Queens Blvd | ![M](/src/mta_od_data/bullets/M.svg) | 84,107 | 112,495 | 8:00 AM | 8,048 |
| Queens Blvd | ![R](/src/mta_od_data/bullets/R.svg) | 82,899 | 110,967 | 5:00 PM | 8,626 |
| Queens Blvd | ![FX](/src/mta_od_data/bullets/FX.svg) | 1,041 | 1,337 | 8:00 AM | 441 |
| Queens Blvd east | ![E](/src/mta_od_data/bullets/E.svg) | 105,178 | 133,094 | 7:00 AM | 9,222 |
| Queens Blvd east | ![F](/src/mta_od_data/bullets/F.svg) | 82,060 | 113,287 | 8:00 AM | 7,570 |
| Queens Blvd east | ![F local](/src/mta_od_data/bullets/FL.svg) | 81,496 | 112,528 | 8:00 AM | 7,329 |
| Queens Blvd east | ![FX](/src/mta_od_data/bullets/FX.svg) | 565 | 758 | 8:00 AM | 241 |
| Queens Blvd express | ![E](/src/mta_od_data/bullets/E.svg) | 199,830 | 247,480 | 5:00 PM | 19,938 |
| Queens Blvd express | ![F](/src/mta_od_data/bullets/F.svg) | 97,135 | 129,479 | 5:00 PM | 9,470 |
| Queens Blvd express | ![F local](/src/mta_od_data/bullets/FL.svg) | 96,515 | 128,675 | 5:00 PM | 9,279 |
| Queens Blvd express | ![FX](/src/mta_od_data/bullets/FX.svg) | 620 | 803 | 8:00 AM | 265 |
| Queens Blvd local | ![F](/src/mta_od_data/bullets/F.svg) | 94,443 | 129,111 | 8:00 AM | 7,793 |
| Queens Blvd local | ![F local](/src/mta_od_data/bullets/FL.svg) | 93,857 | 128,323 | 8:00 AM | 7,539 |
| Queens Blvd local | ![M](/src/mta_od_data/bullets/M.svg) | 83,630 | 111,782 | 8:00 AM | 7,985 |
| Queens Blvd local | ![R](/src/mta_od_data/bullets/R.svg) | 82,899 | 110,967 | 5:00 PM | 8,626 |
| Queens Blvd local | ![E](/src/mta_od_data/bullets/E.svg) | 32,773 | 40,884 | 10:00 PM | 4,800 |
| Queens Blvd local | ![FX](/src/mta_od_data/bullets/FX.svg) | 586 | 787 | 8:00 AM | 254 |
| Queens Blvd west | ![E](/src/mta_od_data/bullets/E.svg) | 205,391 | 253,702 | 5:00 PM | 18,910 |
| Queens Blvd west | ![F](/src/mta_od_data/bullets/F.svg) | 111,784 | 148,396 | 5:00 PM | 9,470 |
| Queens Blvd west | ![F local](/src/mta_od_data/bullets/FL.svg) | 111,164 | 147,592 | 5:00 PM | 9,279 |
| Queens Blvd west | ![M](/src/mta_od_data/bullets/M.svg) | 83,630 | 111,782 | 8:00 AM | 7,985 |
| Queens Blvd west | ![R](/src/mta_od_data/bullets/R.svg) | 82,899 | 110,967 | 5:00 PM | 8,626 |
| Queens Blvd west | ![FX](/src/mta_od_data/bullets/FX.svg) | 620 | 803 | 8:00 AM | 265 |
| Queens Blvd west express | ![E](/src/mta_od_data/bullets/E.svg) | 190,415 | 235,108 | 5:00 PM | 18,910 |
| Queens Blvd west express | ![F](/src/mta_od_data/bullets/F.svg) | 97,135 | 129,479 | 5:00 PM | 9,470 |
| Queens Blvd west express | ![F local](/src/mta_od_data/bullets/FL.svg) | 96,515 | 128,675 | 5:00 PM | 9,279 |
| Queens Blvd west express | ![FX](/src/mta_od_data/bullets/FX.svg) | 620 | 803 | 8:00 AM | 265 |
| Queens Blvd west local | ![M](/src/mta_od_data/bullets/M.svg) | 83,630 | 111,782 | 8:00 AM | 7,985 |
| Queens Blvd west local | ![R](/src/mta_od_data/bullets/R.svg) | 82,899 | 110,967 | 5:00 PM | 8,626 |
| Queens Blvd west local | ![E](/src/mta_od_data/bullets/E.svg) | 15,046 | 18,692 | 10:00 PM | 3,853 |
| Queens Blvd west local | ![F](/src/mta_od_data/bullets/F.svg) | 14,672 | 18,948 | 10:00 PM | 4,425 |
| Queens Blvd west local | ![F local](/src/mta_od_data/bullets/FL.svg) | 14,672 | 18,948 | 10:00 PM | 4,425 |
| Rockaway | ![A](/src/mta_od_data/bullets/A.svg) | 27,390 | 48,997 | 7:00 AM | 2,436 |
| Rockaway | ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 2,777 | 5,432 | 4:00 PM | 242 |
| Rockaway Park branch | ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 2,777 | 5,432 | 4:00 PM | 242 |
| Rockaway Park branch | ![A](/src/mta_od_data/bullets/A.svg) | 424 | 834 | 7:00 AM | 150 |
| SAS Phase 1 | ![Q](/src/mta_od_data/bullets/Q.svg) | 141,856 | 184,482 | 8:00 AM | 14,298 |
| SAS Phase 1 | ![N](/src/mta_od_data/bullets/N.svg) | 5,765 | 7,481 | 4:00 PM | 2,753 |
| SAS Phase 1 | ![R](/src/mta_od_data/bullets/R.svg) | 783 | 1,005 | 7:00 AM | 783 |
| Sea Beach | ![N](/src/mta_od_data/bullets/N.svg) | 78,452 | 86,170 | 5:00 PM | 7,328 |
| Sea Beach | ![W](/src/mta_od_data/bullets/W.svg) | 502 | 542 | 7:00 AM | 285 |
| Upper Culver | ![F](/src/mta_od_data/bullets/F.svg) | 104,121 | 133,632 | 8:00 AM | 10,793 |
| Upper Culver | ![F local](/src/mta_od_data/bullets/FL.svg) | 101,982 | 130,759 | 8:00 AM | 10,793 |
| Upper Culver | ![G](/src/mta_od_data/bullets/G.svg) | 38,364 | 45,600 | 8:00 AM | 3,459 |
| Upper Culver | ![FX](/src/mta_od_data/bullets/FX.svg) | 2,357 | 3,162 | 7:00 AM | 1,382 |
| Upper Culver express | ![F](/src/mta_od_data/bullets/F.svg) | 2,357 | 3,162 | 7:00 AM | 1,382 |
| Upper Culver express | ![FX](/src/mta_od_data/bullets/FX.svg) | 2,357 | 3,162 | 7:00 AM | 1,382 |
| Upper Culver local | ![F](/src/mta_od_data/bullets/F.svg) | 101,982 | 130,759 | 8:00 AM | 10,793 |
| Upper Culver local | ![F local](/src/mta_od_data/bullets/FL.svg) | 101,982 | 130,759 | 8:00 AM | 10,793 |
| Upper Culver local | ![G](/src/mta_od_data/bullets/G.svg) | 38,364 | 45,600 | 8:00 AM | 3,459 |
| West End | ![D](/src/mta_od_data/bullets/D.svg) | 81,801 | 106,892 | 7:00 AM | 7,850 |
| West End | ![W](/src/mta_od_data/bullets/W.svg) | 69 | 88 | 10:00 AM | 43 |
| West End | ![R](/src/mta_od_data/bullets/R.svg) | 33 | 42 | 9:00 AM | 33 |
| White Plains Rd | ![2](/src/mta_od_data/bullets/2.svg) | 98,647 | 150,943 | 7:00 AM | 8,793 |
| White Plains Rd | ![5](/src/mta_od_data/bullets/5.svg) | 77,743 | 113,042 | 7:00 AM | 8,960 |
| White Plains Rd express | ![5](/src/mta_od_data/bullets/5.svg) | 20,674 | 30,721 | 7:00 AM | 4,630 |
| White Plains Rd local | ![2](/src/mta_od_data/bullets/2.svg) | 84,088 | 128,593 | 7:00 AM | 7,648 |
| White Plains Rd local | ![5](/src/mta_od_data/bullets/5.svg) | 38,248 | 55,681 | 3:00 PM | 4,568 |

</details>

## Charts

### Riders by Line and Route

<details open>
<summary>Chart</summary>

![Riders by Line and Route](by_line_and_route-riders.svg)

</details>
