# Ridership by Line and Route

This report splits each line's ridership by route.
Line ridership is everyone on a train over any part of the line's track, including riders just passing through.
A rider's trip counts once for each line and route, even if it rides them more than once.
A line with express tracks also has separate rows for its `local` and `express` tracks.
A route with an express variant (![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg) ![7](/src/mta_od_data/bullets/7.svg) ![F](/src/mta_od_data/bullets/F.svg)) has three rows: for example, `5` counts all its riders, `5L` those on local trains, and `5X` those on express trains.

The figures are averages per weekday, including fare evaders, over 22 weekdays from 2025-09-16 to 2025-09-22.
The MTA's origin-destination (OD) data estimates how many riders travel between each pair of stations, and `mta-od-data raptor assign-range` works out which trains they take.
The Sep 2025 column shows the riders in the OD data for these dates, without scaling.
The 2019 column scales the OD data for these dates to match the station entries counted in 2019.

- Peak Hour: the hour with the most riders joining the line, by the Sep 2025 figures. It is labeled with the time it starts. Riders join a line by getting on a train there, or by already being on board when the train enters the line's track.
- Riders in Peak Hour: the riders who join in that hour.

Produced by `mta-od-data ridership --by line --by route --month 2025-09 --markdown-out src/mta_od_data/ridership/2025-09/by_line_and_route.md`.

## Table

<details>
<summary>Table</summary>

| Line | Route | Sep 2025 | 2019 | Peak Hour | Riders in Peak Hour, Sep 2025 |
| --- | --- | ---: | ---: | --- | ---: |
| 4 Av | ![R](/src/mta_od_data/bullets/R.svg) | 149,498 | 185,013 | 8:00 AM | 15,633 |
| 4 Av | ![N](/src/mta_od_data/bullets/N.svg) | 96,562 | 110,014 | 7:00 AM | 8,383 |
| 4 Av | ![D](/src/mta_od_data/bullets/D.svg) | 78,825 | 101,723 | 8:00 AM | 6,926 |
| 4 Av | ![W](/src/mta_od_data/bullets/W.svg) | 1,922 | 2,344 | 7:00 AM | 1,080 |
| 4 Av express | ![N](/src/mta_od_data/bullets/N.svg) | 85,772 | 97,728 | 7:00 AM | 8,329 |
| 4 Av express | ![D](/src/mta_od_data/bullets/D.svg) | 66,401 | 85,981 | 8:00 AM | 6,926 |
| 4 Av local | ![R](/src/mta_od_data/bullets/R.svg) | 114,644 | 141,408 | 8:00 AM | 11,758 |
| 4 Av local | ![N](/src/mta_od_data/bullets/N.svg) | 12,335 | 13,980 | 5:00 AM | 2,050 |
| 4 Av local | ![D](/src/mta_od_data/bullets/D.svg) | 10,700 | 13,536 | 5:00 AM | 1,918 |
| 4 Av local | ![W](/src/mta_od_data/bullets/W.svg) | 1,267 | 1,502 | 7:00 AM | 601 |
| 42 St Shuttle | ![S (42 St)](/src/mta_od_data/bullets/GS.svg) | 50,582 | 67,847 | 5:00 PM | 5,793 |
| 53 St | ![E](/src/mta_od_data/bullets/E.svg) | 269,555 | 349,701 | 5:00 PM | 28,419 |
| 53 St | ![M](/src/mta_od_data/bullets/M.svg) | 60,524 | 81,796 | 8:00 AM | 5,928 |
| 6 Av | ![F](/src/mta_od_data/bullets/F.svg) | 353,487 | 448,035 | 5:00 PM | 36,404 |
| 6 Av | ![F local](/src/mta_od_data/bullets/FL.svg) | 348,408 | 441,493 | 5:00 PM | 33,769 |
| 6 Av | ![D](/src/mta_od_data/bullets/D.svg) | 187,881 | 255,949 | 5:00 PM | 18,164 |
| 6 Av | ![B](/src/mta_od_data/bullets/B.svg) | 159,387 | 208,422 | 5:00 PM | 18,530 |
| 6 Av | ![M](/src/mta_od_data/bullets/M.svg) | 121,394 | 164,689 | 5:00 PM | 12,594 |
| 6 Av | ![FX](/src/mta_od_data/bullets/FX.svg) | 5,079 | 6,542 | 5:00 PM | 2,634 |
| 6 Av express | ![D](/src/mta_od_data/bullets/D.svg) | 140,613 | 191,910 | 8:00 AM | 13,878 |
| 6 Av express | ![B](/src/mta_od_data/bullets/B.svg) | 119,664 | 157,732 | 5:00 PM | 14,410 |
| 6 Av local | ![F](/src/mta_od_data/bullets/F.svg) | 242,999 | 311,129 | 5:00 PM | 25,213 |
| 6 Av local | ![F local](/src/mta_od_data/bullets/FL.svg) | 239,685 | 306,811 | 5:00 PM | 23,179 |
| 6 Av local | ![M](/src/mta_od_data/bullets/M.svg) | 94,736 | 129,368 | 5:00 PM | 10,445 |
| 6 Av local | ![FX](/src/mta_od_data/bullets/FX.svg) | 3,314 | 4,318 | 5:00 PM | 2,034 |
| 63 St | ![F](/src/mta_od_data/bullets/F.svg) | 199,910 | 255,645 | 5:00 PM | 19,089 |
| 63 St | ![F local](/src/mta_od_data/bullets/FL.svg) | 198,668 | 254,041 | 5:00 PM | 18,609 |
| 63 St | ![Q](/src/mta_od_data/bullets/Q.svg) | 108,959 | 142,436 | 8:00 AM | 11,332 |
| 63 St | ![N](/src/mta_od_data/bullets/N.svg) | 4,441 | 5,778 | 4:00 PM | 1,605 |
| 63 St | ![FX](/src/mta_od_data/bullets/FX.svg) | 1,268 | 1,643 | 8:00 AM | 485 |
| 63 St | ![R](/src/mta_od_data/bullets/R.svg) | 484 | 630 | 7:00 AM | 484 |
| 8 Av | ![A](/src/mta_od_data/bullets/A.svg) | 356,128 | 490,341 | 5:00 PM | 39,377 |
| 8 Av | ![C](/src/mta_od_data/bullets/C.svg) | 205,354 | 265,386 | 6:00 PM | 17,419 |
| 8 Av | ![E](/src/mta_od_data/bullets/E.svg) | 188,063 | 245,943 | 5:00 PM | 19,811 |
| 8 Av | ![D](/src/mta_od_data/bullets/D.svg) | 89,419 | 133,140 | 8:00 AM | 7,416 |
| 8 Av | ![B](/src/mta_od_data/bullets/B.svg) | 79,770 | 103,665 | 5:00 PM | 10,148 |
| 8 Av express | ![A](/src/mta_od_data/bullets/A.svg) | 276,812 | 376,912 | 5:00 PM | 31,565 |
| 8 Av express | ![D](/src/mta_od_data/bullets/D.svg) | 89,419 | 133,140 | 8:00 AM | 7,416 |
| 8 Av local | ![E](/src/mta_od_data/bullets/E.svg) | 187,173 | 244,541 | 5:00 PM | 19,691 |
| 8 Av local | ![C](/src/mta_od_data/bullets/C.svg) | 171,769 | 219,699 | 6:00 PM | 15,259 |
| 8 Av local | ![B](/src/mta_od_data/bullets/B.svg) | 79,770 | 103,665 | 5:00 PM | 10,148 |
| 8 Av local | ![A](/src/mta_od_data/bullets/A.svg) | 23,034 | 30,279 | 11:00 PM | 10,812 |
| Astoria | ![N](/src/mta_od_data/bullets/N.svg) | 56,826 | 66,066 | 5:00 PM | 5,803 |
| Astoria | ![W](/src/mta_od_data/bullets/W.svg) | 48,073 | 56,593 | 8:00 AM | 5,800 |
| Brighton | ![Q](/src/mta_od_data/bullets/Q.svg) | 162,900 | 213,980 | 8:00 AM | 14,337 |
| Brighton | ![B](/src/mta_od_data/bullets/B.svg) | 91,577 | 124,764 | 8:00 AM | 9,761 |
| Brighton express | ![B](/src/mta_od_data/bullets/B.svg) | 70,677 | 98,013 | 8:00 AM | 7,681 |
| Brighton local | ![Q](/src/mta_od_data/bullets/Q.svg) | 115,629 | 152,710 | 8:00 AM | 10,523 |
| Broadway | ![R](/src/mta_od_data/bullets/R.svg) | 233,035 | 314,799 | 5:00 PM | 24,396 |
| Broadway | ![Q](/src/mta_od_data/bullets/Q.svg) | 231,730 | 305,472 | 5:00 PM | 23,381 |
| Broadway | ![N](/src/mta_od_data/bullets/N.svg) | 202,615 | 251,155 | 5:00 PM | 19,666 |
| Broadway | ![W](/src/mta_od_data/bullets/W.svg) | 138,451 | 181,102 | 5:00 PM | 14,067 |
| Broadway express | ![Q](/src/mta_od_data/bullets/Q.svg) | 226,180 | 298,210 | 5:00 PM | 23,381 |
| Broadway express | ![N](/src/mta_od_data/bullets/N.svg) | 111,173 | 136,619 | 5:00 PM | 12,421 |
| Broadway local | ![R](/src/mta_od_data/bullets/R.svg) | 150,717 | 205,825 | 5:00 PM | 15,799 |
| Broadway local | ![N](/src/mta_od_data/bullets/N.svg) | 119,632 | 147,291 | 5:00 PM | 10,852 |
| Broadway local | ![W](/src/mta_od_data/bullets/W.svg) | 114,721 | 152,188 | 5:00 PM | 11,507 |
| Broadway local | ![Q](/src/mta_od_data/bullets/Q.svg) | 11,378 | 14,669 | 12:00 AM | 4,077 |
| Broadway-7 Av | ![1](/src/mta_od_data/bullets/1.svg) | 528,703 | 699,333 | 5:00 PM | 53,714 |
| Broadway-7 Av | ![2](/src/mta_od_data/bullets/2.svg) | 244,181 | 337,084 | 5:00 PM | 23,923 |
| Broadway-7 Av | ![3](/src/mta_od_data/bullets/3.svg) | 189,264 | 260,921 | 8:00 AM | 20,854 |
| Broadway-7 Av express | ![2](/src/mta_od_data/bullets/2.svg) | 215,558 | 297,716 | 5:00 PM | 21,301 |
| Broadway-7 Av express | ![3](/src/mta_od_data/bullets/3.svg) | 167,556 | 230,459 | 8:00 AM | 18,628 |
| Broadway-7 Av local | ![1](/src/mta_od_data/bullets/1.svg) | 393,568 | 520,471 | 5:00 PM | 38,995 |
| Broadway-7 Av local | ![2](/src/mta_od_data/bullets/2.svg) | 6,957 | 9,551 | 1:00 AM | 2,089 |
| Canarsie | ![L](/src/mta_od_data/bullets/L.svg) | 398,952 | 450,747 | 5:00 PM | 37,836 |
| Concourse | ![D](/src/mta_od_data/bullets/D.svg) | 82,883 | 132,307 | 3:00 PM | 6,685 |
| Concourse | ![B](/src/mta_od_data/bullets/B.svg) | 37,604 | 57,378 | 7:00 AM | 5,724 |
| Concourse express | ![D](/src/mta_od_data/bullets/D.svg) | 15,392 | 25,838 | 8:00 AM | 3,308 |
| Concourse express | ![B](/src/mta_od_data/bullets/B.svg) | 31 | 58 | 9:00 AM | 31 |
| Concourse local | ![D](/src/mta_od_data/bullets/D.svg) | 75,372 | 119,602 | 3:00 PM | 6,667 |
| Concourse local | ![B](/src/mta_od_data/bullets/B.svg) | 37,603 | 57,375 | 7:00 AM | 5,724 |
| Crosstown | ![G](/src/mta_od_data/bullets/G.svg) | 140,622 | 163,053 | 5:00 PM | 12,923 |
| Culver | ![F](/src/mta_od_data/bullets/F.svg) | 120,859 | 155,721 | 8:00 AM | 12,748 |
| Culver | ![F local](/src/mta_od_data/bullets/FL.svg) | 118,229 | 152,198 | 8:00 AM | 12,748 |
| Culver | ![G](/src/mta_od_data/bullets/G.svg) | 49,098 | 58,100 | 8:00 AM | 4,285 |
| Culver | ![FX](/src/mta_od_data/bullets/FX.svg) | 2,909 | 3,892 | 7:00 AM | 1,757 |
| Culver express | ![F](/src/mta_od_data/bullets/F.svg) | 2,653 | 3,556 | 7:00 AM | 1,558 |
| Culver express | ![FX](/src/mta_od_data/bullets/FX.svg) | 2,653 | 3,556 | 7:00 AM | 1,558 |
| Culver local | ![F](/src/mta_od_data/bullets/F.svg) | 116,845 | 150,523 | 8:00 AM | 12,482 |
| Culver local | ![F local](/src/mta_od_data/bullets/FL.svg) | 115,175 | 148,255 | 8:00 AM | 12,482 |
| Culver local | ![G](/src/mta_od_data/bullets/G.svg) | 40,211 | 47,772 | 8:00 AM | 3,651 |
| Culver local | ![FX](/src/mta_od_data/bullets/FX.svg) | 1,691 | 2,295 | 7:00 AM | 1,055 |
| Dyre Av | ![5](/src/mta_od_data/bullets/5.svg) | 26,911 | 40,735 | 7:00 AM | 3,101 |
| Eastern Pkwy | ![3](/src/mta_od_data/bullets/3.svg) | 99,553 | 136,809 | 8:00 AM | 10,291 |
| Eastern Pkwy | ![2](/src/mta_od_data/bullets/2.svg) | 91,859 | 120,006 | 8:00 AM | 9,427 |
| Eastern Pkwy | ![4](/src/mta_od_data/bullets/4.svg) | 84,215 | 114,318 | 7:00 AM | 7,655 |
| Eastern Pkwy | ![5](/src/mta_od_data/bullets/5.svg) | 79,617 | 104,985 | 8:00 AM | 8,630 |
| Eastern Pkwy express | ![4](/src/mta_od_data/bullets/4.svg) | 81,067 | 110,073 | 7:00 AM | 7,624 |
| Eastern Pkwy express | ![5](/src/mta_od_data/bullets/5.svg) | 74,442 | 98,224 | 8:00 AM | 8,528 |
| Eastern Pkwy local | ![3](/src/mta_od_data/bullets/3.svg) | 73,782 | 100,779 | 8:00 AM | 7,132 |
| Eastern Pkwy local | ![2](/src/mta_od_data/bullets/2.svg) | 69,087 | 89,597 | 8:00 AM | 6,447 |
| Eastern Pkwy local | ![4](/src/mta_od_data/bullets/4.svg) | 7,550 | 10,273 | 5:00 AM | 2,008 |
| Eastern Pkwy local | ![5](/src/mta_od_data/bullets/5.svg) | 192 | 274 | 5:00 AM | 174 |
| Far Rockaway branch | ![A](/src/mta_od_data/bullets/A.svg) | 17,237 | 35,445 | 7:00 AM | 1,689 |
| Flushing | ![7](/src/mta_od_data/bullets/7.svg) | 545,591 | 630,443 | 5:00 PM | 53,735 |
| Flushing | ![7 local](/src/mta_od_data/bullets/7L.svg) | 442,721 | 512,151 | 5:00 PM | 36,077 |
| Flushing | ![7X](/src/mta_od_data/bullets/7X.svg) | 107,485 | 123,888 | 5:00 PM | 17,659 |
| Flushing express | ![7](/src/mta_od_data/bullets/7.svg) | 45,926 | 51,455 | 5:00 PM | 8,021 |
| Flushing express | ![7X](/src/mta_od_data/bullets/7X.svg) | 45,926 | 51,455 | 5:00 PM | 8,021 |
| Flushing local | ![7](/src/mta_od_data/bullets/7.svg) | 270,256 | 301,367 | 5:00 PM | 22,203 |
| Flushing local | ![7 local](/src/mta_od_data/bullets/7L.svg) | 249,106 | 277,661 | 7:00 AM | 18,413 |
| Flushing local | ![7X](/src/mta_od_data/bullets/7X.svg) | 22,002 | 24,674 | 5:00 PM | 5,597 |
| Franklin Av Shuttle | ![S (Franklin Av)](/src/mta_od_data/bullets/FS.svg) | 14,292 | 19,033 | 8:00 AM | 1,243 |
| Fulton St | ![A](/src/mta_od_data/bullets/A.svg) | 180,010 | 252,939 | 5:00 PM | 16,452 |
| Fulton St | ![C](/src/mta_od_data/bullets/C.svg) | 96,851 | 126,457 | 5:00 PM | 8,840 |
| Fulton St express | ![A](/src/mta_od_data/bullets/A.svg) | 142,472 | 202,608 | 5:00 PM | 14,327 |
| Fulton St local | ![C](/src/mta_od_data/bullets/C.svg) | 83,434 | 109,867 | 5:00 PM | 7,578 |
| Fulton St local | ![A](/src/mta_od_data/bullets/A.svg) | 15,037 | 20,755 | 11:00 PM | 3,880 |
| Hillside Av | ![F](/src/mta_od_data/bullets/F.svg) | 58,162 | 80,745 | 5:00 PM | 5,024 |
| Hillside Av | ![F local](/src/mta_od_data/bullets/FL.svg) | 57,789 | 80,245 | 7:00 AM | 4,991 |
| Hillside Av | ![E](/src/mta_od_data/bullets/E.svg) | 2,494 | 3,584 | 7:00 AM | 982 |
| Hillside Av | ![FX](/src/mta_od_data/bullets/FX.svg) | 373 | 501 | 8:00 AM | 153 |
| Hillside Av express | ![E](/src/mta_od_data/bullets/E.svg) | 2,322 | 3,345 | 7:00 AM | 982 |
| Hillside Av local | ![F](/src/mta_od_data/bullets/F.svg) | 58,162 | 80,745 | 5:00 PM | 5,024 |
| Hillside Av local | ![F local](/src/mta_od_data/bullets/FL.svg) | 57,789 | 80,245 | 7:00 AM | 4,991 |
| Hillside Av local | ![FX](/src/mta_od_data/bullets/FX.svg) | 373 | 501 | 8:00 AM | 153 |
| Hillside Av local | ![E](/src/mta_od_data/bullets/E.svg) | 171 | 239 | 8:00 PM | 171 |
| Jamaica | ![J](/src/mta_od_data/bullets/J.svg) | 136,391 | 184,228 | 4:00 PM | 10,723 |
| Jamaica | ![M](/src/mta_od_data/bullets/M.svg) | 58,571 | 78,296 | 8:00 AM | 6,146 |
| Jamaica | ![Z](/src/mta_od_data/bullets/Z.svg) | 9,574 | 12,949 | 5:00 PM | 3,509 |
| Jamaica express | ![J](/src/mta_od_data/bullets/J.svg) | 24,373 | 33,348 | 9:00 AM | 3,210 |
| Jamaica express | ![Z](/src/mta_od_data/bullets/Z.svg) | 4,272 | 5,843 | 8:00 AM | 1,982 |
| Jamaica local | ![J](/src/mta_od_data/bullets/J.svg) | 69,690 | 94,357 | 4:00 PM | 5,344 |
| Jamaica local | ![M](/src/mta_od_data/bullets/M.svg) | 51,341 | 68,120 | 8:00 AM | 5,357 |
| Jamaica local | ![Z](/src/mta_od_data/bullets/Z.svg) | 4,558 | 6,251 | 8:00 AM | 1,628 |
| Jerome Av | ![4](/src/mta_od_data/bullets/4.svg) | 168,652 | 239,085 | 7:00 AM | 13,846 |
| Jerome Av express | ![4](/src/mta_od_data/bullets/4.svg) | 408 | 602 | 10:00 AM | 146 |
| Jerome Av local | ![4](/src/mta_od_data/bullets/4.svg) | 168,643 | 239,071 | 7:00 AM | 13,846 |
| Lefferts branch | ![A](/src/mta_od_data/bullets/A.svg) | 17,210 | 26,170 | 7:00 AM | 1,832 |
| Lenox Av | ![2](/src/mta_od_data/bullets/2.svg) | 98,593 | 145,046 | 8:00 AM | 8,676 |
| Lenox Av | ![3](/src/mta_od_data/bullets/3.svg) | 33,530 | 49,361 | 8:00 AM | 3,216 |
| Lexington Av | ![6](/src/mta_od_data/bullets/6.svg) | 500,928 | 654,570 | 8:00 AM | 48,787 |
| Lexington Av | ![6 local](/src/mta_od_data/bullets/6L.svg) | 377,473 | 491,063 | 8:00 AM | 33,468 |
| Lexington Av | ![4](/src/mta_od_data/bullets/4.svg) | 357,953 | 487,513 | 5:00 PM | 33,301 |
| Lexington Av | ![5](/src/mta_od_data/bullets/5.svg) | 257,219 | 350,965 | 8:00 AM | 28,637 |
| Lexington Av | ![6X](/src/mta_od_data/bullets/6X.svg) | 124,070 | 164,294 | 8:00 AM | 15,319 |
| Lexington Av express | ![4](/src/mta_od_data/bullets/4.svg) | 297,993 | 400,330 | 5:00 PM | 27,516 |
| Lexington Av express | ![5](/src/mta_od_data/bullets/5.svg) | 221,542 | 298,400 | 8:00 AM | 24,622 |
| Lexington Av local | ![6](/src/mta_od_data/bullets/6.svg) | 500,928 | 654,570 | 8:00 AM | 48,787 |
| Lexington Av local | ![6 local](/src/mta_od_data/bullets/6L.svg) | 377,473 | 491,063 | 8:00 AM | 33,468 |
| Lexington Av local | ![6X](/src/mta_od_data/bullets/6X.svg) | 124,070 | 164,294 | 8:00 AM | 15,319 |
| Lexington Av local | ![4](/src/mta_od_data/bullets/4.svg) | 7,330 | 9,759 | 5:00 AM | 1,523 |
| Lower Culver | ![F](/src/mta_od_data/bullets/F.svg) | 42,265 | 57,379 | 7:00 AM | 4,515 |
| Lower Culver | ![F local](/src/mta_od_data/bullets/FL.svg) | 40,524 | 55,019 | 8:00 AM | 4,192 |
| Lower Culver | ![FX](/src/mta_od_data/bullets/FX.svg) | 1,742 | 2,360 | 7:00 AM | 1,090 |
| Lower Culver local | ![F](/src/mta_od_data/bullets/F.svg) | 39,161 | 53,370 | 7:00 AM | 4,220 |
| Lower Culver local | ![F local](/src/mta_od_data/bullets/FL.svg) | 37,469 | 51,075 | 8:00 AM | 3,926 |
| Lower Culver local | ![FX](/src/mta_od_data/bullets/FX.svg) | 1,691 | 2,295 | 7:00 AM | 1,055 |
| Manhattan Bridge | ![Q](/src/mta_od_data/bullets/Q.svg) | 108,893 | 142,185 | 8:00 AM | 11,254 |
| Manhattan Bridge | ![N](/src/mta_od_data/bullets/N.svg) | 71,715 | 84,656 | 5:00 PM | 7,370 |
| Manhattan Bridge | ![D](/src/mta_od_data/bullets/D.svg) | 60,917 | 78,136 | 5:00 PM | 5,529 |
| Manhattan Bridge | ![B](/src/mta_od_data/bullets/B.svg) | 58,838 | 78,023 | 5:00 PM | 6,480 |
| Myrtle Av | ![M](/src/mta_od_data/bullets/M.svg) | 50,111 | 63,003 | 8:00 AM | 4,526 |
| Nassau St | ![J](/src/mta_od_data/bullets/J.svg) | 61,687 | 85,646 | 4:00 PM | 4,605 |
| Nassau St | ![Z](/src/mta_od_data/bullets/Z.svg) | 4,823 | 6,807 | 8:00 AM | 2,584 |
| Nostrand Av | ![5](/src/mta_od_data/bullets/5.svg) | 46,516 | 59,977 | 7:00 AM | 5,356 |
| Nostrand Av | ![2](/src/mta_od_data/bullets/2.svg) | 41,859 | 53,880 | 8:00 AM | 3,617 |
| Pelham | ![6](/src/mta_od_data/bullets/6.svg) | 132,255 | 192,126 | 7:00 AM | 14,528 |
| Pelham | ![6 local](/src/mta_od_data/bullets/6L.svg) | 94,310 | 134,869 | 7:00 AM | 8,239 |
| Pelham | ![6X](/src/mta_od_data/bullets/6X.svg) | 42,003 | 63,050 | 7:00 AM | 6,289 |
| Pelham express | ![6](/src/mta_od_data/bullets/6.svg) | 36,926 | 55,556 | 7:00 AM | 5,536 |
| Pelham express | ![6X](/src/mta_od_data/bullets/6X.svg) | 36,926 | 55,556 | 7:00 AM | 5,536 |
| Pelham local | ![6](/src/mta_od_data/bullets/6.svg) | 84,110 | 120,455 | 7:00 AM | 7,293 |
| Pelham local | ![6 local](/src/mta_od_data/bullets/6L.svg) | 84,110 | 120,455 | 7:00 AM | 7,293 |
| Queens Blvd | ![E](/src/mta_od_data/bullets/E.svg) | 243,597 | 301,747 | 5:00 PM | 22,140 |
| Queens Blvd | ![F](/src/mta_od_data/bullets/F.svg) | 195,279 | 251,550 | 5:00 PM | 18,109 |
| Queens Blvd | ![F local](/src/mta_od_data/bullets/FL.svg) | 194,220 | 250,193 | 5:00 PM | 17,826 |
| Queens Blvd | ![R](/src/mta_od_data/bullets/R.svg) | 86,079 | 115,042 | 5:00 PM | 8,854 |
| Queens Blvd | ![M](/src/mta_od_data/bullets/M.svg) | 83,098 | 111,609 | 8:00 AM | 8,231 |
| Queens Blvd | ![FX](/src/mta_od_data/bullets/FX.svg) | 1,059 | 1,357 | 8:00 AM | 463 |
| Queens Blvd east | ![E](/src/mta_od_data/bullets/E.svg) | 110,735 | 140,092 | 7:00 AM | 9,872 |
| Queens Blvd east | ![F](/src/mta_od_data/bullets/F.svg) | 85,628 | 118,017 | 8:00 AM | 8,035 |
| Queens Blvd east | ![F local](/src/mta_od_data/bullets/FL.svg) | 85,042 | 117,231 | 8:00 AM | 7,785 |
| Queens Blvd east | ![FX](/src/mta_od_data/bullets/FX.svg) | 586 | 786 | 8:00 AM | 250 |
| Queens Blvd express | ![E](/src/mta_od_data/bullets/E.svg) | 216,406 | 267,549 | 5:00 PM | 21,459 |
| Queens Blvd express | ![F](/src/mta_od_data/bullets/F.svg) | 83,665 | 113,374 | 5:00 PM | 8,288 |
| Queens Blvd express | ![F local](/src/mta_od_data/bullets/FL.svg) | 83,119 | 112,660 | 5:00 PM | 8,104 |
| Queens Blvd express | ![FX](/src/mta_od_data/bullets/FX.svg) | 546 | 714 | 8:00 AM | 249 |
| Queens Blvd local | ![F](/src/mta_od_data/bullets/F.svg) | 98,479 | 134,372 | 8:00 AM | 8,262 |
| Queens Blvd local | ![F local](/src/mta_od_data/bullets/FL.svg) | 97,871 | 133,558 | 8:00 AM | 8,000 |
| Queens Blvd local | ![R](/src/mta_od_data/bullets/R.svg) | 86,079 | 115,042 | 5:00 PM | 8,854 |
| Queens Blvd local | ![M](/src/mta_od_data/bullets/M.svg) | 83,098 | 111,609 | 8:00 AM | 8,231 |
| Queens Blvd local | ![E](/src/mta_od_data/bullets/E.svg) | 33,956 | 42,232 | 10:00 PM | 4,933 |
| Queens Blvd local | ![FX](/src/mta_od_data/bullets/FX.svg) | 608 | 815 | 8:00 AM | 262 |
| Queens Blvd west | ![E](/src/mta_od_data/bullets/E.svg) | 221,955 | 273,616 | 5:00 PM | 20,423 |
| Queens Blvd west | ![F](/src/mta_od_data/bullets/F.svg) | 98,714 | 132,697 | 5:00 PM | 8,288 |
| Queens Blvd west | ![F local](/src/mta_od_data/bullets/FL.svg) | 98,168 | 131,983 | 5:00 PM | 8,104 |
| Queens Blvd west | ![R](/src/mta_od_data/bullets/R.svg) | 86,079 | 115,042 | 5:00 PM | 8,854 |
| Queens Blvd west | ![M](/src/mta_od_data/bullets/M.svg) | 83,098 | 111,609 | 8:00 AM | 8,231 |
| Queens Blvd west | ![FX](/src/mta_od_data/bullets/FX.svg) | 546 | 714 | 8:00 AM | 249 |
| Queens Blvd west express | ![E](/src/mta_od_data/bullets/E.svg) | 206,814 | 254,939 | 5:00 PM | 20,423 |
| Queens Blvd west express | ![F](/src/mta_od_data/bullets/F.svg) | 83,665 | 113,374 | 5:00 PM | 8,288 |
| Queens Blvd west express | ![F local](/src/mta_od_data/bullets/FL.svg) | 83,119 | 112,660 | 5:00 PM | 8,104 |
| Queens Blvd west express | ![FX](/src/mta_od_data/bullets/FX.svg) | 546 | 714 | 8:00 AM | 249 |
| Queens Blvd west local | ![R](/src/mta_od_data/bullets/R.svg) | 86,079 | 115,042 | 5:00 PM | 8,854 |
| Queens Blvd west local | ![M](/src/mta_od_data/bullets/M.svg) | 83,098 | 111,609 | 8:00 AM | 8,231 |
| Queens Blvd west local | ![E](/src/mta_od_data/bullets/E.svg) | 15,223 | 18,792 | 10:00 PM | 3,942 |
| Queens Blvd west local | ![F](/src/mta_od_data/bullets/F.svg) | 15,072 | 19,356 | 10:00 PM | 4,602 |
| Queens Blvd west local | ![F local](/src/mta_od_data/bullets/FL.svg) | 15,072 | 19,356 | 10:00 PM | 4,602 |
| Rockaway | ![A](/src/mta_od_data/bullets/A.svg) | 29,252 | 52,113 | 7:00 AM | 2,611 |
| Rockaway | ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3,264 | 6,450 | 4:00 PM | 285 |
| Rockaway Park branch | ![S (Rockaway Park)](/src/mta_od_data/bullets/H.svg) | 3,264 | 6,450 | 4:00 PM | 285 |
| Rockaway Park branch | ![A](/src/mta_od_data/bullets/A.svg) | 448 | 886 | 7:00 AM | 154 |
| SAS Phase 1 | ![Q](/src/mta_od_data/bullets/Q.svg) | 148,550 | 192,808 | 8:00 AM | 15,636 |
| SAS Phase 1 | ![N](/src/mta_od_data/bullets/N.svg) | 6,061 | 7,850 | 4:00 PM | 2,865 |
| SAS Phase 1 | ![R](/src/mta_od_data/bullets/R.svg) | 822 | 1,054 | 7:00 AM | 822 |
| Sea Beach | ![N](/src/mta_od_data/bullets/N.svg) | 81,927 | 89,883 | 7:00 AM | 7,579 |
| Sea Beach | ![W](/src/mta_od_data/bullets/W.svg) | 539 | 581 | 7:00 AM | 300 |
| Upper Culver | ![F](/src/mta_od_data/bullets/F.svg) | 109,697 | 140,630 | 8:00 AM | 11,795 |
| Upper Culver | ![F local](/src/mta_od_data/bullets/FL.svg) | 107,321 | 137,441 | 8:00 AM | 11,795 |
| Upper Culver | ![G](/src/mta_od_data/bullets/G.svg) | 40,211 | 47,772 | 8:00 AM | 3,651 |
| Upper Culver | ![FX](/src/mta_od_data/bullets/FX.svg) | 2,653 | 3,556 | 7:00 AM | 1,558 |
| Upper Culver express | ![F](/src/mta_od_data/bullets/F.svg) | 2,653 | 3,556 | 7:00 AM | 1,558 |
| Upper Culver express | ![FX](/src/mta_od_data/bullets/FX.svg) | 2,653 | 3,556 | 7:00 AM | 1,558 |
| Upper Culver local | ![F](/src/mta_od_data/bullets/F.svg) | 107,321 | 137,441 | 8:00 AM | 11,795 |
| Upper Culver local | ![F local](/src/mta_od_data/bullets/FL.svg) | 107,321 | 137,441 | 8:00 AM | 11,795 |
| Upper Culver local | ![G](/src/mta_od_data/bullets/G.svg) | 40,211 | 47,772 | 8:00 AM | 3,651 |
| West End | ![D](/src/mta_od_data/bullets/D.svg) | 85,252 | 111,300 | 7:00 AM | 8,614 |
| West End | ![W](/src/mta_od_data/bullets/W.svg) | 72 | 92 | 10:00 AM | 49 |
| West End | ![R](/src/mta_od_data/bullets/R.svg) | 36 | 46 | 9:00 AM | 36 |
| White Plains Rd | ![2](/src/mta_od_data/bullets/2.svg) | 103,503 | 158,207 | 7:00 AM | 9,803 |
| White Plains Rd | ![5](/src/mta_od_data/bullets/5.svg) | 82,525 | 119,933 | 7:00 AM | 9,898 |
| White Plains Rd express | ![5](/src/mta_od_data/bullets/5.svg) | 22,315 | 33,171 | 7:00 AM | 5,098 |
| White Plains Rd local | ![2](/src/mta_od_data/bullets/2.svg) | 88,559 | 135,284 | 7:00 AM | 8,554 |
| White Plains Rd local | ![5](/src/mta_od_data/bullets/5.svg) | 40,581 | 59,056 | 3:00 PM | 4,944 |

</details>

## Charts

### Riders by Line and Route

<details open>
<summary>Chart</summary>

![Riders by Line and Route](by_line_and_route-riders.svg)

</details>
