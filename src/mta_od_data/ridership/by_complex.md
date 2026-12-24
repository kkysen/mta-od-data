# Ridership by Complex

This report counts the riders getting on and off trains at each station complex, a group of stations joined by free transfers.
It also counts riders changing trains there, and riders staying on trains that stop there.

The figures are averages per weekday, including fare evaders, over 103 weekdays from 2025-08-19 to 2025-12-22.
The MTA's origin-destination (OD) data estimates how many riders travel between each pair of stations, and `mta-od-data raptor assign-range` works out which trains they take.
The Aug-Dec 2025 column shows the riders in the OD data for these dates, without scaling.
The 2019 column scales the OD data for these dates to match the station entries counted in 2019.

- On + Off: riders getting on or off trains. A rider changing trains counts both getting off and getting on.
- Only On + Off is shown for every way of counting riders. The other columns use the Aug-Dec 2025 riders.
- Transfers On + Off: the part of On + Off that is transfers, meaning every time getting on except the first of a rider's trip, and every time getting off except the last.
- Riders Transferring: riders changing from one train to another. Each change counts once, though it is both an off and an on. If a rider gets off in one place and walks to get on in another, the change counts in both.
- Staying On: riders who stay on a train that stops there.
- Peak Hour: the hour with the most riders getting on or off, by the Aug-Dec 2025 figures. It is labeled with the time it starts.
- On + Off in Peak Hour: the riders getting on or off in that hour.

Produced by `mta-od-data ridership --by complex --markdown-out src/mta_od_data/ridership/by_complex.md`.

## Table

<details>
<summary>Table</summary>

| Complex | On + Off, Aug-Dec 2025 | On + Off, 2019 | On, Aug-Dec 2025 | Off, Aug-Dec 2025 | Transfers On + Off, Aug-Dec 2025 | Riders Transferring, Aug-Dec 2025 | Staying On, Aug-Dec 2025 | Peak Hour | On + Off in Peak Hour, Aug-Dec 2025 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| Times Sq-42 St/PABT/Bryant Pk/5 Av (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![7](/src/mta_od_data/bullets/7.svg) ![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg) ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![S](/src/mta_od_data/bullets/S.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 1,092,849 | 1,426,723 | 547,037 | 545,811 | 669,825 | 334,912 | 977,044 | 5:00 PM | 111,767 |
| Times Sq-42 St/PABT (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![7](/src/mta_od_data/bullets/7.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![S](/src/mta_od_data/bullets/S.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 906,633 | 1,184,948 | 452,197 | 454,436 | 588,844 | 307,327 | 558,475 | 5:00 PM | 91,883 |
| 14 St-Union Sq (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg) ![L](/src/mta_od_data/bullets/L.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 639,607 | 803,868 | 316,790 | 322,816 | 465,407 | 232,704 | 511,212 | 5:00 PM | 63,294 |
| Grand Central-42 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg) ![7](/src/mta_od_data/bullets/7.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 533,429 | 690,750 | 268,196 | 265,232 | 272,308 | 136,154 | 366,249 | 5:00 PM | 55,386 |
| Jackson Hts-Roosevelt Av/74 St-Broadway (![7](/src/mta_od_data/bullets/7.svg) ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 402,134 | 483,619 | 202,016 | 200,117 | 303,406 | 151,703 | 314,156 | 5:00 PM | 38,380 |
| 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 333,915 | 471,264 | 166,067 | 167,848 | 150,731 | 75,365 | 466,611 | 5:00 PM | 35,643 |
| Atlantic Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 315,032 | 403,168 | 157,234 | 157,798 | 239,887 | 119,943 | 392,306 | 8:00 AM | 29,847 |
| Fulton St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 277,202 | 388,467 | 137,637 | 139,565 | 127,989 | 63,994 | 346,537 | 5:00 PM | 27,771 |
| Lexington Av/59 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 262,838 | 343,615 | 128,007 | 134,831 | 174,289 | 106,615 | 406,894 | 5:00 PM | 26,858 |
| W 4 St-Wash Sq (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg) ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 246,519 | 317,246 | 122,113 | 124,406 | 163,998 | 81,999 | 380,572 | 5:00 PM | 25,864 |
| 59 St-Columbus Circle (![1](/src/mta_od_data/bullets/1.svg) ![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 244,704 | 325,800 | 120,949 | 123,755 | 120,856 | 60,428 | 333,138 | 5:00 PM | 22,750 |
| 14 St/6 Av (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![F](/src/mta_od_data/bullets/F.svg) ![L](/src/mta_od_data/bullets/L.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 242,726 | 304,477 | 120,221 | 122,506 | 162,266 | 81,133 | 391,013 | 5:00 PM | 24,273 |
| Lexington Av/51-53 Sts (![6](/src/mta_od_data/bullets/6.svg) ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | 218,824 | 293,608 | 108,710 | 110,114 | 117,109 | 58,555 | 291,427 | 5:00 PM | 21,497 |
| Jay St-MetroTech (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 215,478 | 286,671 | 107,036 | 108,443 | 150,470 | 75,235 | 218,894 | 5:00 PM | 21,493 |
| Broadway-Lafayette St/Bleecker St (![6](/src/mta_od_data/bullets/6.svg) ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 189,497 | 236,162 | 93,390 | 96,108 | 114,226 | 57,113 | 287,176 | 5:00 PM | 17,942 |
| 42 St-Bryant Pk/5 Av (![7](/src/mta_od_data/bullets/7.svg) ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 186,216 | 241,775 | 94,840 | 91,375 | 80,980 | 53,395 | 418,569 | 5:00 PM | 19,883 |
| 125 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | 172,114 | 247,179 | 86,562 | 85,552 | 132,764 | 66,382 | 193,754 | 7:00 AM | 16,889 |
| 14 St/8 Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![L](/src/mta_od_data/bullets/L.svg)) | 163,147 | 192,625 | 80,421 | 82,727 | 79,922 | 39,961 | 172,567 | 5:00 PM | 15,958 |
| Court Sq-23 St (![7](/src/mta_od_data/bullets/7.svg) ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 161,435 | 188,295 | 80,156 | 81,279 | 114,960 | 57,480 | 348,948 | 5:00 PM | 15,987 |
| 96 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 161,156 | 214,547 | 80,434 | 80,722 | 102,018 | 51,009 | 189,590 | 8:00 AM | 15,964 |
| Broadway Junction (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![J](/src/mta_od_data/bullets/J.svg) ![L](/src/mta_od_data/bullets/L.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 149,686 | 202,515 | 74,866 | 74,820 | 136,251 | 68,125 | 121,082 | 5:00 PM | 13,366 |
| 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 149,356 | 202,511 | 73,732 | 75,623 | 43,565 | 21,782 | 267,457 | 5:00 PM | 16,670 |
| Queensboro Plaza (![7](/src/mta_od_data/bullets/7.svg) ![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 142,790 | 169,032 | 71,089 | 71,700 | 118,329 | 59,164 | 210,168 | 8:00 AM | 12,700 |
| 34 St-Penn Station (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 141,555 | 181,135 | 72,596 | 68,960 | 2,768 | 1,384 | 182,628 | 5:00 PM | 14,602 |
| Lexington Av/63 St (![M](/src/mta_od_data/bullets/M.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 137,557 | 179,230 | 70,573 | 66,984 | 104,428 | 71,685 | 180,616 | 5:00 PM | 14,225 |
| Canal St (![6](/src/mta_od_data/bullets/6.svg) ![J](/src/mta_od_data/bullets/J.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 132,430 | 175,819 | 65,393 | 67,037 | 50,858 | 25,429 | 225,897 | 5:00 PM | 13,017 |
| Chambers St/WTC/Park Pl/Cortlandt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 132,158 | 195,696 | 65,812 | 66,346 | 27,287 | 13,643 | 273,155 | 5:00 PM | 14,650 |
| 34 St-Penn Station (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 127,985 | 188,600 | 65,238 | 62,747 | 6,200 | 3,100 | 253,289 | 5:00 PM | 13,493 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 127,641 | 164,767 | 63,622 | 64,019 | 94,717 | 47,359 | 226,422 | 5:00 PM | 13,812 |
| 86 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | 121,047 | 150,587 | 59,971 | 61,076 | 43,145 | 21,573 | 268,515 | 8:00 AM | 12,468 |
| 72 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 114,209 | 146,954 | 56,453 | 57,756 | 47,316 | 23,658 | 265,950 | 5:00 PM | 10,657 |
| Chambers St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 102,034 | 134,978 | 50,470 | 51,564 | 69,242 | 34,621 | 159,818 | 5:00 PM | 12,357 |
| DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 99,271 | 126,643 | 49,507 | 49,764 | 59,807 | 29,903 | 184,996 | 8:00 AM | 9,866 |
| Metropolitan Av/Lorimer St (![G](/src/mta_od_data/bullets/G.svg) ![L](/src/mta_od_data/bullets/L.svg)) | 98,890 | 108,581 | 49,130 | 49,759 | 68,788 | 34,394 | 177,576 | 5:00 PM | 9,107 |
| Flushing-Main St (![7](/src/mta_od_data/bullets/7.svg)) | 98,472 | 116,152 | 50,494 | 47,978 | 0 | 0 | 0 | 5:00 PM | 8,891 |
| Delancey St-Essex St (![F](/src/mta_od_data/bullets/F.svg) ![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 91,666 | 111,347 | 45,158 | 46,508 | 38,713 | 19,357 | 178,493 | 5:00 PM | 9,273 |
| 149 St-Hostos (![2](/src/mta_od_data/bullets/2.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 90,211 | 134,397 | 45,145 | 45,066 | 71,560 | 35,780 | 204,067 | 5:00 PM | 8,373 |
| Hoyt-Schermerhorn Sts (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 88,572 | 110,052 | 44,149 | 44,423 | 67,135 | 33,567 | 183,095 | 5:00 PM | 8,652 |
| 161 St-Yankee Stadium (![4](/src/mta_od_data/bullets/4.svg) ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 87,137 | 125,187 | 43,702 | 43,435 | 49,058 | 24,529 | 134,770 | 5:00 PM | 7,587 |
| 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 84,726 | 108,386 | 41,297 | 43,429 | 23,581 | 11,790 | 188,684 | 5:00 PM | 8,093 |
| 145 St (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 80,648 | 114,755 | 40,392 | 40,256 | 43,728 | 21,864 | 155,874 | 8:00 AM | 8,478 |
| 168 St-Washington Hts (![1](/src/mta_od_data/bullets/1.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 79,898 | 102,390 | 39,644 | 40,254 | 42,063 | 21,032 | 109,269 | 5:00 PM | 7,089 |
| Franklin Av/Botanic Garden (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 77,667 | 104,494 | 38,636 | 39,032 | 51,754 | 25,877 | 134,054 | 8:00 AM | 8,621 |
| Forest Hills-71 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 75,699 | 99,356 | 37,930 | 37,768 | 29,718 | 14,859 | 161,246 | 8:00 AM | 7,225 |
| Brooklyn Bridge-City Hall/Chambers St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 74,012 | 104,826 | 36,548 | 37,464 | 27,313 | 13,657 | 228,202 | 5:00 PM | 6,843 |
| Myrtle-Wyckoff Avs (![L](/src/mta_od_data/bullets/L.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 71,311 | 80,894 | 35,862 | 35,449 | 34,546 | 17,273 | 74,518 | 5:00 PM | 6,098 |
| 36 St (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 70,762 | 82,624 | 35,277 | 35,484 | 43,606 | 21,803 | 172,460 | 5:00 PM | 7,244 |
| 125 St (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 69,726 | 97,651 | 34,901 | 34,825 | 27,300 | 13,650 | 177,564 | 5:00 PM | 6,840 |
| Sutphin Blvd-Archer Av-JFK (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 67,980 | 75,754 | 36,986 | 30,994 | 21,304 | 10,652 | 54,608 | 5:00 PM | 6,924 |
| Queens Plaza (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 65,188 | 77,177 | 32,502 | 32,686 | 34,811 | 17,406 | 240,328 | 8:00 AM | 7,628 |
| 4 Av-9 St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 64,949 | 78,750 | 32,319 | 32,629 | 43,142 | 21,571 | 131,001 | 8:00 AM | 5,632 |
| Borough Hall/Court St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 62,150 | 92,684 | 30,629 | 31,521 | 13,491 | 6,745 | 194,525 | 8:00 AM | 6,767 |
| Bedford Av (![L](/src/mta_od_data/bullets/L.svg)) | 61,850 | 55,960 | 30,147 | 31,703 | 0 | 0 | 159,392 | 6:00 PM | 6,133 |
| Jamaica Center (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 57,471 | 81,782 | 29,855 | 27,616 | 9,970 | 4,985 | 0 | 7:00 AM | 5,260 |
| Whitehall St-South Ferry (![1](/src/mta_od_data/bullets/1.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 56,097 | 83,418 | 28,365 | 27,732 | 8,472 | 4,236 | 22,741 | 5:00 PM | 5,881 |
| 50 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 54,970 | 65,730 | 27,389 | 27,581 | 14,999 | 7,499 | 144,743 | 5:00 PM | 4,514 |
| 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) | 54,662 | 68,073 | 27,228 | 27,434 | 996 | 498 | 71,432 | 8:00 AM | 5,478 |
| Kew Gardens-Union Tpke (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | 51,492 | 71,939 | 25,781 | 25,711 | 13,759 | 6,880 | 137,167 | 8:00 AM | 5,535 |
| Crown Hts-Utica Av (![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg)) | 51,156 | 71,801 | 26,334 | 24,822 | 15,087 | 7,544 | 29,711 | 8:00 AM | 5,030 |
| 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 50,791 | 54,712 | 25,186 | 25,605 | 176 | 88 | 108,646 | 5:00 PM | 5,180 |
| 34 St-Hudson Yards (![7](/src/mta_od_data/bullets/7.svg)) | 50,523 | 42,806 | 25,021 | 25,502 | 0 | 0 | 0 | 5:00 PM | 5,976 |
| 23 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 48,343 | 64,381 | 23,917 | 24,426 | 0 | 0 | 131,595 | 5:00 PM | 5,322 |
| Junction Blvd (![7](/src/mta_od_data/bullets/7.svg)) | 48,334 | 48,857 | 24,427 | 23,908 | 3,814 | 1,907 | 149,508 | 7:00 AM | 4,661 |
| 59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 48,303 | 55,267 | 24,377 | 23,926 | 26,058 | 13,029 | 90,294 | 7:00 AM | 5,347 |
| 77 St (![6](/src/mta_od_data/bullets/6.svg)) | 47,954 | 55,987 | 23,853 | 24,102 | 53 | 26 | 110,844 | 8:00 AM | 5,012 |
| 1 Av (![L](/src/mta_od_data/bullets/L.svg)) | 47,682 | 40,012 | 23,504 | 24,178 | 0 | 0 | 191,044 | 5:00 PM | 4,458 |
| 23 St-Baruch College (![6](/src/mta_od_data/bullets/6.svg)) | 46,755 | 66,715 | 23,127 | 23,627 | 0 | 0 | 111,009 | 5:00 PM | 4,462 |
| 33 St (![6](/src/mta_od_data/bullets/6.svg)) | 46,119 | 64,788 | 23,116 | 23,003 | 0 | 0 | 125,317 | 5:00 PM | 4,724 |
| 50 St (![1](/src/mta_od_data/bullets/1.svg)) | 44,544 | 59,113 | 22,097 | 22,447 | 0 | 0 | 142,551 | 5:00 PM | 4,879 |
| 68 St-Hunter College (![6](/src/mta_od_data/bullets/6.svg)) | 44,336 | 54,131 | 21,617 | 22,718 | 263 | 131 | 138,238 | 8:00 AM | 4,250 |
| Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 44,094 | 57,279 | 22,211 | 21,884 | 11,686 | 5,843 | 50,689 | 8:00 AM | 4,169 |
| 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) | 42,580 | 55,731 | 21,510 | 21,070 | 55 | 28 | 30,473 | 8:00 AM | 4,730 |
| Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 42,227 | 55,363 | 20,568 | 21,659 | 385 | 192 | 101,544 | 5:00 PM | 3,947 |
| 5 Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | 41,494 | 72,139 | 20,331 | 21,163 | 7,258 | 3,629 | 202,778 | 5:00 PM | 5,686 |
| Myrtle Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 40,770 | 53,942 | 20,572 | 20,198 | 20,896 | 10,448 | 64,484 | 8:00 AM | 5,401 |
| Bowling Green (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 38,835 | 60,966 | 19,315 | 19,520 | 115 | 58 | 97,436 | 8:00 AM | 4,209 |
| Coney Island-Stillwell Av (![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 38,259 | 45,955 | 19,641 | 18,618 | 16,427 | 8,213 | 0 | 8:00 AM | 3,220 |
| Canal St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 36,818 | 54,417 | 17,919 | 18,900 | 5,503 | 2,752 | 164,183 | 5:00 PM | 3,937 |
| 23 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 36,574 | 51,565 | 18,058 | 18,516 | 26 | 13 | 114,350 | 5:00 PM | 3,472 |
| 66 St-Lincoln Center (![1](/src/mta_od_data/bullets/1.svg)) | 36,311 | 51,535 | 17,856 | 18,455 | 7 | 4 | 132,829 | 5:00 PM | 3,342 |
| 3 Av-149 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 36,303 | 54,449 | 18,547 | 17,756 | 5,572 | 2,786 | 107,727 | 8:00 AM | 4,721 |
| Nevins St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 35,359 | 47,824 | 17,622 | 17,738 | 19,421 | 9,711 | 164,985 | 5:00 PM | 3,430 |
| 23 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 34,571 | 53,051 | 16,827 | 17,744 | 0 | 0 | 75,306 | 5:00 PM | 3,679 |
| 61 St-Woodside (![7](/src/mta_od_data/bullets/7.svg)) | 34,258 | 42,988 | 17,284 | 16,974 | 4,493 | 2,246 | 149,166 | 8:00 AM | 3,093 |
| 103 St-Corona Plaza (![7](/src/mta_od_data/bullets/7.svg)) | 33,865 | 37,353 | 17,539 | 16,326 | 0 | 0 | 95,047 | 5:00 PM | 2,986 |
| 28 St (![6](/src/mta_od_data/bullets/6.svg)) | 33,767 | 41,730 | 16,914 | 16,853 | 0 | 0 | 124,230 | 5:00 PM | 3,338 |
| Nostrand Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 32,494 | 41,473 | 16,397 | 16,096 | 3,379 | 1,690 | 139,479 | 5:00 PM | 3,032 |
| Wall St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 32,261 | 52,937 | 15,767 | 16,494 | 0 | 0 | 81,453 | 5:00 PM | 3,811 |
| Woodhaven Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 31,900 | 44,095 | 15,880 | 16,020 | 0 | 0 | 44,241 | 5:00 PM | 2,975 |
| Grand Av-Newtown (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 31,736 | 39,036 | 15,867 | 15,869 | 0 | 0 | 66,537 | 7:00 AM | 2,946 |
| 90 St-Elmhurst Av (![7](/src/mta_od_data/bullets/7.svg)) | 31,617 | 34,104 | 15,782 | 15,835 | 10 | 5 | 144,903 | 5:00 PM | 2,645 |
| Utica Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 31,610 | 44,134 | 16,019 | 15,591 | 7,516 | 3,758 | 115,954 | 8:00 AM | 3,313 |
| Mets-Willets Point (![7](/src/mta_od_data/bullets/7.svg)) | 31,576 | 30,002 | 15,211 | 16,365 | 14,328 | 7,164 | 90,214 | 2:00 PM | 3,860 |
| Vernon Blvd-Jackson Av (![7](/src/mta_od_data/bullets/7.svg)) | 31,021 | 33,388 | 15,423 | 15,598 | 13 | 7 | 149,842 | 8:00 AM | 3,388 |
| WTC Cortlandt (![1](/src/mta_od_data/bullets/1.svg)) | 30,970 | 31,155 | 15,728 | 15,242 | 0 | 0 | 34,664 | 5:00 PM | 3,636 |
| 2 Av (![F](/src/mta_od_data/bullets/F.svg)) | 30,862 | 39,227 | 14,976 | 15,886 | 0 | 0 | 122,609 | 6:00 PM | 2,770 |
| 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) | 30,473 | 41,213 | 15,504 | 14,970 | 2 | 1 | 0 | 8:00 AM | 3,374 |
| 8 St-NYU (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 30,430 | 39,115 | 14,827 | 15,603 | 36 | 18 | 54,156 | 5:00 PM | 3,066 |
| 96 St (![6](/src/mta_od_data/bullets/6.svg)) | 29,976 | 37,310 | 14,971 | 15,005 | 54 | 27 | 89,311 | 8:00 AM | 3,313 |
| 86 St (![1](/src/mta_od_data/bullets/1.svg)) | 29,907 | 39,216 | 14,869 | 15,038 | 35 | 17 | 110,098 | 8:00 AM | 2,797 |
| E 180 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 29,554 | 41,173 | 14,876 | 14,678 | 16,816 | 8,408 | 60,975 | 7:00 AM | 3,483 |
| Flatbush Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 29,467 | 40,826 | 15,125 | 14,342 | 0 | 0 | 0 | 8:00 AM | 2,867 |
| Prospect Park (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 28,947 | 38,778 | 14,318 | 14,629 | 12,276 | 6,138 | 131,559 | 8:00 AM | 2,729 |
| Spring St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 28,839 | 34,199 | 13,940 | 14,899 | 0 | 0 | 73,486 | 5:00 PM | 3,026 |
| Jamaica-179 St (![F](/src/mta_od_data/bullets/F.svg)) | 28,786 | 43,245 | 14,825 | 13,961 | 10 | 5 | 0 | 7:00 AM | 2,876 |
| Wall St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 28,371 | 42,997 | 14,061 | 14,310 | 0 | 0 | 123,138 | 5:00 PM | 3,175 |
| 5 Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 28,258 | 37,237 | 13,765 | 14,494 | 560 | 280 | 106,363 | 5:00 PM | 2,835 |
| 57 St (![M](/src/mta_od_data/bullets/M.svg)) | 27,727 | 33,450 | 13,436 | 14,291 | 545 | 273 | 105,220 | 5:00 PM | 2,638 |
| Astor Pl (![6](/src/mta_od_data/bullets/6.svg)) | 27,525 | 37,379 | 13,496 | 14,028 | 0 | 0 | 88,859 | 5:00 PM | 2,537 |
| Bergen St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 26,945 | 31,987 | 13,518 | 13,427 | 6,255 | 3,128 | 102,874 | 5:00 PM | 2,615 |
| 46 St-Bliss St (![7](/src/mta_od_data/bullets/7.svg)) | 26,749 | 30,624 | 13,343 | 13,406 | 1,335 | 668 | 163,327 | 5:00 PM | 2,323 |
| 116 St-Columbia (![1](/src/mta_od_data/bullets/1.svg)) | 26,416 | 33,715 | 13,154 | 13,262 | 0 | 0 | 104,910 | 5:00 PM | 2,629 |
| Houston St (![1](/src/mta_od_data/bullets/1.svg)) | 26,233 | 33,967 | 12,741 | 13,491 | 25 | 12 | 53,116 | 5:00 PM | 2,815 |
| 82 St-Jackson Hts (![7](/src/mta_od_data/bullets/7.svg)) | 25,970 | 33,406 | 12,966 | 13,004 | 36 | 18 | 164,394 | 4:00 PM | 2,284 |
| East Broadway (![F](/src/mta_od_data/bullets/F.svg)) | 25,812 | 30,701 | 12,663 | 13,149 | 0 | 0 | 103,460 | 5:00 PM | 2,328 |
| York St (![F](/src/mta_od_data/bullets/F.svg)) | 25,801 | 28,470 | 12,687 | 13,115 | 0 | 0 | 93,588 | 5:00 PM | 2,696 |
| 79 St (![1](/src/mta_od_data/bullets/1.svg)) | 25,616 | 32,429 | 12,781 | 12,835 | 37 | 19 | 125,372 | 5:00 PM | 2,438 |
| 111 St (![7](/src/mta_od_data/bullets/7.svg)) | 25,195 | 25,916 | 12,703 | 12,492 | 0 | 0 | 77,352 | 7:00 AM | 2,410 |
| Astoria-Ditmars Blvd (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 24,921 | 38,082 | 12,572 | 12,349 | 0 | 0 | 0 | 8:00 AM | 2,342 |
| Church Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 24,666 | 40,643 | 12,588 | 12,078 | 1,373 | 687 | 111,040 | 8:00 AM | 2,363 |
| Parkchester (![6](/src/mta_od_data/bullets/6.svg)) | 24,127 | 38,791 | 12,158 | 11,970 | 3,308 | 1,654 | 32,099 | 7:00 AM | 2,358 |
| Prince St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 23,828 | 30,906 | 11,460 | 12,368 | 13 | 7 | 43,872 | 5:00 PM | 2,531 |
| Brighton Beach (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 23,794 | 32,342 | 12,109 | 11,685 | 5,936 | 2,968 | 18,607 | 7:00 AM | 2,137 |
| 125 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 23,506 | 32,564 | 11,721 | 11,785 | 287 | 143 | 78,559 | 5:00 PM | 2,224 |
| 28 St (![1](/src/mta_od_data/bullets/1.svg)) | 23,235 | 33,199 | 11,412 | 11,823 | 0 | 0 | 94,076 | 5:00 PM | 2,330 |
| 81 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 23,076 | 28,892 | 11,477 | 11,599 | 0 | 0 | 71,074 | 5:00 PM | 2,596 |
| 30 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 23,043 | 37,468 | 11,686 | 11,357 | 0 | 0 | 41,199 | 8:00 AM | 2,288 |
| Newkirk Plaza (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 23,000 | 31,037 | 11,698 | 11,302 | 6,743 | 3,372 | 86,833 | 8:00 AM | 2,347 |
| 63 Dr-Rego Park (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 22,908 | 32,850 | 11,542 | 11,366 | 0 | 0 | 31,571 | 5:00 PM | 2,167 |
| 28 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 22,710 | 29,993 | 11,027 | 11,683 | 1 | 1 | 87,939 | 5:00 PM | 2,284 |
| 23 St (![1](/src/mta_od_data/bullets/1.svg)) | 22,548 | 32,180 | 11,007 | 11,541 | 0 | 0 | 84,961 | 5:00 PM | 2,187 |
| Elmhurst Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 22,453 | 25,952 | 11,299 | 11,153 | 0 | 0 | 90,965 | 7:00 AM | 1,926 |
| Carroll St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 22,410 | 26,381 | 11,302 | 11,107 | 1,000 | 500 | 88,988 | 8:00 AM | 2,379 |
| Marcy Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 22,403 | 32,078 | 11,259 | 11,144 | 1,172 | 586 | 85,648 | 8:00 AM | 2,301 |
| Canarsie-Rockaway Pkwy (![L](/src/mta_od_data/bullets/L.svg)) | 22,216 | 31,802 | 11,699 | 10,517 | 12 | 6 | 0 | 7:00 AM | 2,233 |
| Franklin Av (![C](/src/mta_od_data/bullets/C.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 22,140 | 30,363 | 11,107 | 11,034 | 13,362 | 6,681 | 43,174 | 5:00 PM | 1,931 |
| Hunts Point Av (![6](/src/mta_od_data/bullets/6.svg)) | 22,100 | 31,114 | 11,308 | 10,793 | 6,599 | 3,300 | 69,194 | 7:00 AM | 2,170 |
| Spring St (![6](/src/mta_od_data/bullets/6.svg)) | 22,032 | 25,850 | 10,685 | 11,347 | 0 | 0 | 34,036 | 5:00 PM | 2,052 |
| 116 St (![6](/src/mta_od_data/bullets/6.svg)) | 21,682 | 30,100 | 11,023 | 10,659 | 273 | 137 | 67,430 | 8:00 AM | 2,059 |
| DeKalb Av (![L](/src/mta_od_data/bullets/L.svg)) | 21,602 | 23,531 | 10,839 | 10,763 | 0 | 0 | 94,474 | 8:00 AM | 1,917 |
| 7 Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 21,355 | 26,224 | 10,553 | 10,802 | 537 | 269 | 58,560 | 8:00 AM | 2,359 |
| Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 21,220 | 29,866 | 10,840 | 10,379 | 1,031 | 516 | 33,342 | 5:00 PM | 2,166 |
| Christopher St-Stonewall (![1](/src/mta_od_data/bullets/1.svg)) | 21,130 | 22,851 | 10,308 | 10,823 | 0 | 0 | 70,119 | 6:00 PM | 1,916 |
| 103 St (![6](/src/mta_od_data/bullets/6.svg)) | 21,011 | 28,046 | 10,653 | 10,357 | 105 | 52 | 81,932 | 8:00 AM | 2,171 |
| Broadway (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 20,704 | 21,803 | 10,393 | 10,311 | 0 | 0 | 62,398 | 8:00 AM | 2,116 |
| 110 St (![1](/src/mta_od_data/bullets/1.svg)) | 20,598 | 25,062 | 10,357 | 10,241 | 0 | 0 | 123,309 | 5:00 PM | 1,905 |
| Steinway St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 20,532 | 31,505 | 10,198 | 10,334 | 96 | 48 | 76,096 | 5:00 PM | 1,892 |
| 21 St-Queensbridge (![M](/src/mta_od_data/bullets/M.svg)) | 20,324 | 25,071 | 10,240 | 10,084 | 40 | 20 | 124,421 | 8:00 AM | 1,762 |
| 103 St (![1](/src/mta_od_data/bullets/1.svg)) | 20,095 | 25,393 | 10,093 | 10,002 | 0 | 0 | 137,040 | 5:00 PM | 1,786 |
| 86 St (![R](/src/mta_od_data/bullets/R.svg)) | 19,682 | 23,964 | 10,151 | 9,531 | 0 | 0 | 8,795 | 5:00 PM | 1,984 |
| 137 St-City College (![1](/src/mta_od_data/bullets/1.svg)) | 19,587 | 27,217 | 9,812 | 9,775 | 0 | 0 | 84,406 | 8:00 AM | 1,661 |
| 86 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 19,566 | 22,960 | 9,784 | 9,782 | 0 | 0 | 58,968 | 8:00 AM | 1,927 |
| High St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 19,469 | 24,900 | 9,599 | 9,870 | 4 | 2 | 168,052 | 5:00 PM | 2,020 |
| 8 Av (![N](/src/mta_od_data/bullets/N.svg)) | 19,397 | 24,074 | 9,826 | 9,570 | 0 | 0 | 49,053 | 5:00 PM | 1,588 |
| 135 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 19,316 | 30,426 | 9,663 | 9,653 | 1,036 | 518 | 72,619 | 8:00 AM | 1,795 |
| Greenpoint Av (![G](/src/mta_od_data/bullets/G.svg)) | 19,151 | 21,409 | 9,522 | 9,629 | 0 | 0 | 50,276 | 6:00 PM | 1,957 |
| Euclid Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 18,577 | 26,514 | 9,464 | 9,114 | 3,635 | 1,818 | 64,066 | 7:00 AM | 1,796 |
| 72 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 18,389 | 19,183 | 9,127 | 9,262 | 5 | 3 | 88,137 | 5:00 PM | 1,714 |
| 40 St-Lowery St (![7](/src/mta_od_data/bullets/7.svg)) | 18,264 | 22,378 | 9,090 | 9,174 | 391 | 196 | 175,467 | 8:00 AM | 1,816 |
| Church Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 18,252 | 24,185 | 9,341 | 8,911 | 3,327 | 1,664 | 44,288 | 5:00 PM | 2,351 |
| 62 St/New Utrecht Av (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg)) | 18,174 | 21,575 | 9,093 | 9,080 | 10,057 | 5,028 | 89,189 | 7:00 AM | 1,636 |
| 33 St-Rawson St (![7](/src/mta_od_data/bullets/7.svg)) | 17,841 | 22,897 | 8,714 | 9,127 | 17 | 9 | 178,488 | 8:00 AM | 1,819 |
| Astoria Blvd (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 17,747 | 5,029 | 8,998 | 8,748 | 0 | 0 | 24,607 | 8:00 AM | 1,823 |
| Nassau Av (![G](/src/mta_od_data/bullets/G.svg)) | 17,728 | 21,193 | 8,765 | 8,963 | 0 | 0 | 51,390 | 5:00 PM | 1,898 |
| Church Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 17,510 | 22,825 | 8,798 | 8,712 | 2,551 | 1,276 | 29,193 | 7:00 AM | 1,747 |
| 96 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 16,821 | 21,743 | 8,386 | 8,435 | 0 | 0 | 50,666 | 5:00 PM | 1,682 |
| Graham Av (![L](/src/mta_od_data/bullets/L.svg)) | 16,794 | 20,059 | 8,406 | 8,388 | 0 | 0 | 144,303 | 8:00 AM | 1,601 |
| 175 St (![A](/src/mta_od_data/bullets/A.svg)) | 16,774 | 27,952 | 8,614 | 8,160 | 0 | 0 | 43,867 | 5:00 PM | 1,611 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 16,590 | 22,080 | 8,253 | 8,337 | 0 | 0 | 142,002 | 5:00 PM | 1,674 |
| 110 St (![6](/src/mta_od_data/bullets/6.svg)) | 16,517 | 21,433 | 8,398 | 8,119 | 5 | 2 | 76,533 | 8:00 AM | 1,625 |
| Jefferson St (![L](/src/mta_od_data/bullets/L.svg)) | 16,466 | 15,553 | 8,095 | 8,371 | 0 | 0 | 108,999 | 6:00 PM | 1,414 |
| 157 St (![1](/src/mta_od_data/bullets/1.svg)) | 16,205 | 25,409 | 8,138 | 8,067 | 0 | 0 | 68,695 | 5:00 PM | 1,374 |
| 181 St (![1](/src/mta_od_data/bullets/1.svg)) | 16,014 | 22,994 | 8,248 | 7,766 | 0 | 0 | 59,769 | 5:00 PM | 1,339 |
| 181 St (![A](/src/mta_od_data/bullets/A.svg)) | 15,842 | 22,543 | 8,000 | 7,842 | 0 | 0 | 29,420 | 8:00 AM | 1,466 |
| Roosevelt Island (![M](/src/mta_od_data/bullets/M.svg)) | 15,717 | 16,988 | 7,859 | 7,858 | 396 | 198 | 136,150 | 5:00 PM | 1,431 |
| 53 St (![R](/src/mta_od_data/bullets/R.svg)) | 15,569 | 19,178 | 7,940 | 7,629 | 346 | 173 | 49,114 | 7:00 AM | 1,380 |
| 116 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 15,514 | 22,842 | 7,800 | 7,713 | 124 | 62 | 90,193 | 5:00 PM | 1,391 |
| 125 St (![1](/src/mta_od_data/bullets/1.svg)) | 15,209 | 16,860 | 7,570 | 7,639 | 0 | 0 | 97,157 | 5:00 PM | 1,536 |
| Flushing Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 15,107 | 19,259 | 7,653 | 7,454 | 534 | 267 | 54,366 | 5:00 PM | 1,388 |
| Fordham Rd (![4](/src/mta_od_data/bullets/4.svg)) | 14,539 | 20,783 | 7,478 | 7,061 | 0 | 0 | 39,727 | 3:00 PM | 1,176 |
| Bedford-Nostrand Avs (![G](/src/mta_od_data/bullets/G.svg)) | 14,378 | 18,258 | 7,321 | 7,057 | 0 | 0 | 48,095 | 8:00 AM | 1,364 |
| Halsey St (![L](/src/mta_od_data/bullets/L.svg)) | 14,219 | 15,498 | 7,192 | 7,027 | 0 | 0 | 57,529 | 5:00 PM | 1,239 |
| 145 St (![1](/src/mta_od_data/bullets/1.svg)) | 14,181 | 19,411 | 7,093 | 7,088 | 0 | 0 | 77,263 | 4:00 PM | 1,151 |
| Union St (![R](/src/mta_od_data/bullets/R.svg)) | 14,157 | 16,214 | 7,113 | 7,043 | 6 | 3 | 78,178 | 8:00 AM | 1,355 |
| 231 St (![1](/src/mta_od_data/bullets/1.svg)) | 14,098 | 20,554 | 7,086 | 7,013 | 0 | 0 | 16,335 | 7:00 AM | 1,308 |
| 45 St (![R](/src/mta_od_data/bullets/R.svg)) | 14,046 | 16,861 | 7,224 | 6,822 | 109 | 55 | 59,027 | 5:00 PM | 1,253 |
| Burnside Av (![4](/src/mta_od_data/bullets/4.svg)) | 13,875 | 20,977 | 7,237 | 6,638 | 507 | 254 | 58,149 | 7:00 AM | 1,162 |
| Fordham Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 13,857 | 25,478 | 7,048 | 6,809 | 439 | 219 | 27,365 | 5:00 PM | 1,343 |
| Tremont Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 13,855 | 22,646 | 7,115 | 6,740 | 1,850 | 925 | 44,947 | 8:00 AM | 1,603 |
| 46 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 13,779 | 18,938 | 6,882 | 6,897 | 18 | 9 | 72,493 | 8:00 AM | 1,306 |
| 167 St (![4](/src/mta_od_data/bullets/4.svg)) | 13,763 | 17,985 | 7,059 | 6,704 | 94 | 47 | 86,718 | 8:00 AM | 1,304 |
| Morgan Av (![L](/src/mta_od_data/bullets/L.svg)) | 13,735 | 15,286 | 6,736 | 6,999 | 0 | 0 | 120,232 | 5:00 PM | 1,226 |
| Livonia Av (![L](/src/mta_od_data/bullets/L.svg)) | 13,618 | 18,155 | 6,538 | 7,080 | 8,686 | 8,686 | 28,818 | 5:00 PM | 1,227 |
| Inwood-207 St (![A](/src/mta_od_data/bullets/A.svg)) | 13,499 | 19,912 | 6,926 | 6,574 | 0 | 0 | 0 | 8:00 AM | 1,224 |
| Kingsbridge Rd (![4](/src/mta_od_data/bullets/4.svg)) | 13,386 | 18,647 | 6,909 | 6,477 | 0 | 0 | 28,218 | 7:00 AM | 1,288 |
| 67 Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 13,354 | 18,845 | 6,826 | 6,528 | 0 | 0 | 27,451 | 8:00 AM | 1,426 |
| 18 St (![1](/src/mta_od_data/bullets/1.svg)) | 13,291 | 19,717 | 6,474 | 6,817 | 0 | 0 | 83,151 | 5:00 PM | 1,325 |
| Clinton-Washington Avs (![C](/src/mta_od_data/bullets/C.svg)) | 13,155 | 15,428 | 6,628 | 6,527 | 0 | 0 | 46,954 | 8:00 AM | 1,460 |
| 3 Av-138 St (![6](/src/mta_od_data/bullets/6.svg)) | 12,995 | 17,573 | 6,643 | 6,352 | 224 | 112 | 99,520 | 8:00 AM | 1,331 |
| Winthrop St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 12,915 | 13,751 | 6,550 | 6,365 | 0 | 0 | 59,467 | 8:00 AM | 1,356 |
| Bay Ridge Av (![R](/src/mta_od_data/bullets/R.svg)) | 12,911 | 16,110 | 6,587 | 6,324 | 0 | 0 | 36,488 | 8:00 AM | 1,216 |
| 110 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 12,731 | 15,636 | 6,434 | 6,297 | 0 | 0 | 41,042 | 5:00 PM | 1,155 |
| Rector St (![1](/src/mta_od_data/bullets/1.svg)) | 12,673 | 18,456 | 6,356 | 6,317 | 0 | 0 | 25,909 | 5:00 PM | 1,260 |
| 3 Av (![L](/src/mta_od_data/bullets/L.svg)) | 12,541 | 13,036 | 5,987 | 6,554 | 0 | 0 | 216,252 | 6:00 PM | 1,190 |
| Junius St (![3](/src/mta_od_data/bullets/3.svg)) | 12,447 | 16,298 | 6,430 | 6,017 | 8,686 | 8,686 | 14,612 | 4:00 PM | 1,037 |
| 169 St (![F](/src/mta_od_data/bullets/F.svg)) | 12,283 | 16,382 | 6,293 | 5,990 | 0 | 0 | 27,037 | 5:00 PM | 1,063 |
| Hoyt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 12,200 | 15,786 | 5,969 | 6,231 | 0 | 0 | 73,760 | 5:00 PM | 1,208 |
| 167 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 12,121 | 18,548 | 6,110 | 6,011 | 0 | 0 | 52,660 | 4:00 PM | 970 |
| Rockaway Blvd (![A](/src/mta_od_data/bullets/A.svg)) | 12,099 | 16,757 | 6,021 | 6,079 | 743 | 372 | 39,757 | 7:00 AM | 1,088 |
| 191 St (![1](/src/mta_od_data/bullets/1.svg)) | 12,072 | 16,143 | 6,145 | 5,927 | 0 | 0 | 53,367 | 7:00 AM | 1,103 |
| Grand Army Plaza (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 12,029 | 15,790 | 5,946 | 6,083 | 132 | 66 | 68,017 | 8:00 AM | 1,309 |
| Bay Pkwy (![D](/src/mta_od_data/bullets/D.svg)) | 11,906 | 16,372 | 6,005 | 5,901 | 19 | 9 | 13,250 | 8:00 AM | 1,072 |
| 110 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 11,898 | 18,298 | 5,878 | 6,019 | 41 | 20 | 98,847 | 8:00 AM | 1,127 |
| Montrose Av (![L](/src/mta_od_data/bullets/L.svg)) | 11,894 | 14,085 | 5,864 | 6,030 | 0 | 0 | 129,768 | 8:00 AM | 1,066 |
| Parsons Blvd (![F](/src/mta_od_data/bullets/F.svg)) | 11,779 | 14,606 | 6,070 | 5,709 | 705 | 353 | 39,802 | 7:00 AM | 1,186 |
| Simpson St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 11,546 | 16,559 | 5,867 | 5,679 | 0 | 0 | 72,234 | 5:00 PM | 976 |
| Gates Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 11,504 | 15,336 | 5,898 | 5,606 | 52 | 26 | 33,144 | 8:00 AM | 1,042 |
| Fulton St (![G](/src/mta_od_data/bullets/G.svg)) | 11,494 | 12,042 | 5,545 | 5,950 | 0 | 0 | 50,506 | 6:00 PM | 1,019 |
| 36 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 11,458 | 14,391 | 5,701 | 5,757 | 0 | 0 | 81,066 | 8:00 AM | 1,059 |
| Grand St (![L](/src/mta_od_data/bullets/L.svg)) | 11,430 | 13,563 | 5,610 | 5,820 | 0 | 0 | 137,430 | 5:00 PM | 1,009 |
| 170 St (![4](/src/mta_od_data/bullets/4.svg)) | 11,330 | 16,606 | 5,745 | 5,585 | 0 | 0 | 79,008 | 7:00 AM | 1,081 |
| Bay Pkwy (![N](/src/mta_od_data/bullets/N.svg)) | 11,287 | 13,859 | 5,683 | 5,604 | 0 | 0 | 23,536 | 8:00 AM | 1,010 |
| Newkirk Av-Little Haiti (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 11,284 | 14,787 | 5,847 | 5,438 | 0 | 0 | 29,115 | 7:00 AM | 1,065 |
| Briarwood (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | 11,264 | 14,317 | 5,705 | 5,559 | 2,867 | 1,434 | 71,878 | 6:00 PM | 1,051 |
| Northern Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 11,264 | 13,825 | 5,639 | 5,624 | 7 | 3 | 68,340 | 8:00 AM | 1,059 |
| Mosholu Pkwy (![4](/src/mta_od_data/bullets/4.svg)) | 11,219 | 17,906 | 5,604 | 5,614 | 0 | 0 | 10,047 | 7:00 AM | 1,079 |
| Kingston-Throop Avs (![C](/src/mta_od_data/bullets/C.svg)) | 11,199 | 14,213 | 5,701 | 5,499 | 0 | 0 | 33,793 | 8:00 AM | 1,006 |
| Avenue U (![Q](/src/mta_od_data/bullets/Q.svg)) | 10,980 | 14,948 | 5,576 | 5,403 | 0 | 0 | 30,690 | 8:00 AM | 1,065 |
| Franklin St (![1](/src/mta_od_data/bullets/1.svg)) | 10,946 | 11,985 | 5,348 | 5,598 | 4 | 2 | 44,875 | 5:00 PM | 1,128 |
| Fort Hamilton Pkwy (![N](/src/mta_od_data/bullets/N.svg)) | 10,881 | 9,153 | 5,535 | 5,346 | 0 | 0 | 46,874 | 8:00 AM | 1,045 |
| Dyckman St (![1](/src/mta_od_data/bullets/1.svg)) | 10,773 | 13,495 | 5,624 | 5,150 | 0 | 0 | 46,312 | 4:00 PM | 961 |
| Clark St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 10,728 | 11,725 | 5,254 | 5,474 | 0 | 0 | 80,828 | 5:00 PM | 1,036 |
| Broad St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 10,696 | 17,061 | 5,174 | 5,522 | 0 | 0 | 0 | 5:00 PM | 1,250 |
| Pelham Pkwy (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 10,604 | 17,193 | 5,358 | 5,246 | 0 | 0 | 35,702 | 7:00 AM | 882 |
| 116 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 10,536 | 15,201 | 5,352 | 5,184 | 11 | 6 | 37,406 | 5:00 PM | 949 |
| Halsey St (![J](/src/mta_od_data/bullets/J.svg)) | 10,454 | 14,276 | 5,373 | 5,081 | 73 | 37 | 29,785 | 8:00 AM | 964 |
| 79 St (![D](/src/mta_od_data/bullets/D.svg)) | 10,435 | 13,123 | 5,291 | 5,145 | 0 | 0 | 36,919 | 7:00 AM | 1,079 |
| Dyckman St (![A](/src/mta_od_data/bullets/A.svg)) | 10,372 | 14,566 | 5,295 | 5,078 | 4 | 2 | 13,485 | 8:00 AM | 889 |
| Clinton-Washington Avs (![G](/src/mta_od_data/bullets/G.svg)) | 10,276 | 11,451 | 5,126 | 5,149 | 0 | 0 | 50,577 | 8:00 AM | 1,064 |
| Prospect Av (![R](/src/mta_od_data/bullets/R.svg)) | 10,250 | 12,763 | 5,165 | 5,085 | 43 | 22 | 74,243 | 5:00 PM | 1,056 |
| Woodlawn (![4](/src/mta_od_data/bullets/4.svg)) | 10,168 | 14,221 | 5,184 | 4,984 | 0 | 0 | 0 | 7:00 AM | 985 |
| 135 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 10,099 | 13,581 | 5,148 | 4,951 | 792 | 396 | 37,848 | 5:00 PM | 966 |
| 15 St-Prospect Park (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 10,099 | 13,527 | 5,021 | 5,078 | 5 | 2 | 50,071 | 8:00 AM | 1,059 |
| Elder Av (![6](/src/mta_od_data/bullets/6.svg)) | 10,098 | 13,989 | 5,119 | 4,980 | 0 | 0 | 35,464 | 7:00 AM | 950 |
| Ozone Park-Lefferts Blvd (![A](/src/mta_od_data/bullets/A.svg)) | 10,039 | 15,426 | 5,155 | 4,885 | 0 | 0 | 0 | 7:00 AM | 1,024 |
| Cortelyou Rd (![Q](/src/mta_od_data/bullets/Q.svg)) | 9,934 | 12,927 | 5,078 | 4,856 | 0 | 0 | 47,901 | 8:00 AM | 970 |
| Fresh Pond Rd (![M](/src/mta_od_data/bullets/M.svg)) | 9,929 | 12,492 | 5,061 | 4,867 | 0 | 0 | 6,162 | 7:00 AM | 923 |
| 9 Av (![D](/src/mta_od_data/bullets/D.svg)) | 9,850 | 11,753 | 4,960 | 4,890 | 41 | 21 | 55,359 | 8:00 AM | 898 |
| Kosciuszko St (![J](/src/mta_od_data/bullets/J.svg)) | 9,817 | 11,984 | 5,019 | 4,798 | 38 | 19 | 38,454 | 8:00 AM | 858 |
| 18 Av (![D](/src/mta_od_data/bullets/D.svg)) | 9,803 | 12,947 | 4,944 | 4,860 | 0 | 0 | 29,379 | 7:00 AM | 965 |
| Morrison Av-Soundview (![6](/src/mta_od_data/bullets/6.svg)) | 9,803 | 13,970 | 4,990 | 4,813 | 0 | 0 | 27,873 | 7:00 AM | 1,025 |
| 174 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 9,797 | 14,184 | 5,039 | 4,758 | 232 | 116 | 62,263 | 7:00 AM | 903 |
| Fort Hamilton Pkwy (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 9,771 | 12,382 | 4,881 | 4,890 | 0 | 0 | 41,599 | 8:00 AM | 1,053 |
| Bedford Park Blvd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 9,713 | 14,965 | 4,912 | 4,802 | 487 | 244 | 9,312 | 7:00 AM | 993 |
| 207 St (![1](/src/mta_od_data/bullets/1.svg)) | 9,674 | 12,968 | 4,865 | 4,809 | 0 | 0 | 39,256 | 5:00 PM | 794 |
| Norwood-205 St (![D](/src/mta_od_data/bullets/D.svg)) | 9,671 | 17,839 | 4,840 | 4,831 | 0 | 0 | 0 | 7:00 AM | 906 |
| Prospect Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 9,641 | 14,533 | 4,971 | 4,670 | 0 | 0 | 82,767 | 7:00 AM | 859 |
| Canal St (![1](/src/mta_od_data/bullets/1.svg)) | 9,632 | 15,607 | 4,669 | 4,964 | 16 | 8 | 50,791 | 5:00 PM | 1,113 |
| Sutter Av-Rutland Rd (![3](/src/mta_od_data/bullets/3.svg)) | 9,541 | 13,505 | 4,980 | 4,560 | 30 | 15 | 31,459 | 7:00 AM | 912 |
| Avenue M (![Q](/src/mta_od_data/bullets/Q.svg)) | 9,540 | 11,764 | 4,823 | 4,717 | 0 | 0 | 34,087 | 8:00 AM | 1,115 |
| Parkside Av (![Q](/src/mta_od_data/bullets/Q.svg)) | 9,520 | 10,928 | 4,840 | 4,680 | 0 | 0 | 69,461 | 5:00 PM | 919 |
| Kingsbridge Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 9,492 | 16,766 | 4,824 | 4,668 | 0 | 0 | 18,453 | 7:00 AM | 928 |
| Kings Hwy (![N](/src/mta_od_data/bullets/N.svg)) | 9,457 | 9,072 | 4,797 | 4,660 | 33 | 17 | 16,465 | 7:00 AM | 947 |
| Classon Av (![G](/src/mta_od_data/bullets/G.svg)) | 9,181 | 11,468 | 4,703 | 4,477 | 0 | 0 | 50,250 | 8:00 AM | 956 |
| 77 St (![R](/src/mta_od_data/bullets/R.svg)) | 9,150 | 11,862 | 4,707 | 4,443 | 0 | 0 | 28,362 | 7:00 AM | 871 |
| Castle Hill Av (![6](/src/mta_od_data/bullets/6.svg)) | 9,142 | 13,366 | 4,714 | 4,428 | 2 | 1 | 25,885 | 7:00 AM | 938 |
| Lafayette Av (![C](/src/mta_od_data/bullets/C.svg)) | 9,106 | 10,624 | 4,477 | 4,630 | 0 | 0 | 54,019 | 5:00 PM | 864 |
| Van Cortlandt Park-242 St (![1](/src/mta_od_data/bullets/1.svg)) | 9,100 | 14,488 | 4,663 | 4,436 | 0 | 0 | 0 | 7:00 AM | 972 |
| City Hall (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 9,045 | 13,257 | 4,494 | 4,550 | 0 | 0 | 38,026 | 5:00 PM | 973 |
| West Farms Sq-E Tremont Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 9,038 | 14,738 | 4,657 | 4,382 | 335 | 168 | 57,276 | 4:00 PM | 828 |
| Sterling St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 8,984 | 11,392 | 4,588 | 4,397 | 0 | 0 | 71,055 | 8:00 AM | 873 |
| Rector St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 8,983 | 14,767 | 4,567 | 4,416 | 0 | 0 | 34,921 | 5:00 PM | 908 |
| Pelham Bay Park (![6](/src/mta_od_data/bullets/6.svg)) | 8,906 | 14,347 | 4,656 | 4,250 | 0 | 0 | 0 | 7:00 AM | 930 |
| Avenue J (![Q](/src/mta_od_data/bullets/Q.svg)) | 8,831 | 11,988 | 4,487 | 4,344 | 0 | 0 | 38,293 | 8:00 AM | 928 |
| Bay Ridge-95 St (![R](/src/mta_od_data/bullets/R.svg)) | 8,804 | 12,040 | 4,546 | 4,258 | 0 | 0 | 0 | 8:00 AM | 856 |
| Ralph Av (![C](/src/mta_od_data/bullets/C.svg)) | 8,643 | 12,428 | 4,459 | 4,183 | 0 | 0 | 26,417 | 8:00 AM | 702 |
| Gun Hill Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 8,545 | 14,028 | 4,461 | 4,084 | 51 | 25 | 21,754 | 7:00 AM | 758 |
| 138 St-Grand Concourse (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 8,504 | 9,773 | 4,297 | 4,207 | 1,888 | 944 | 149,746 | 3:00 PM | 746 |
| 18 Av (![N](/src/mta_od_data/bullets/N.svg)) | 8,496 | 7,818 | 4,258 | 4,238 | 0 | 0 | 37,709 | 5:00 PM | 817 |
| 170 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 8,458 | 14,575 | 4,338 | 4,120 | 0 | 0 | 46,589 | 7:00 AM | 709 |
| Myrtle-Willoughby Avs (![G](/src/mta_od_data/bullets/G.svg)) | 8,452 | 12,029 | 4,336 | 4,116 | 0 | 0 | 52,450 | 8:00 AM | 806 |
| 176 St (![4](/src/mta_od_data/bullets/4.svg)) | 8,405 | 11,402 | 4,377 | 4,029 | 0 | 0 | 68,770 | 7:00 AM | 828 |
| Rockaway Av (![C](/src/mta_od_data/bullets/C.svg)) | 8,310 | 11,428 | 4,233 | 4,077 | 0 | 0 | 21,781 | 8:00 AM | 706 |
| Jackson Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 8,288 | 11,076 | 4,243 | 4,045 | 0 | 0 | 89,278 | 8:00 AM | 837 |
| Bedford Park Blvd (![4](/src/mta_od_data/bullets/4.svg)) | 8,267 | 10,946 | 4,192 | 4,075 | 0 | 0 | 20,961 | 3:00 PM | 840 |
| Grant Av (![A](/src/mta_od_data/bullets/A.svg)) | 8,229 | 12,149 | 4,214 | 4,016 | 143 | 72 | 58,827 | 7:00 AM | 772 |
| New Lots Av (![3](/src/mta_od_data/bullets/3.svg)) | 8,139 | 11,142 | 4,250 | 3,888 | 175 | 88 | 0 | 7:00 AM | 802 |
| Woodhaven Blvd (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 8,113 | 9,711 | 4,117 | 3,996 | 120 | 60 | 34,401 | 7:00 AM | 775 |
| 36 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 8,112 | 12,373 | 4,006 | 4,106 | 1,328 | 664 | 86,963 | 8:00 AM | 692 |
| 183 St (![4](/src/mta_od_data/bullets/4.svg)) | 8,110 | 11,818 | 4,163 | 3,948 | 0 | 0 | 52,505 | 7:00 AM | 720 |
| Jamaica-Van Wyck (![E](/src/mta_od_data/bullets/E.svg)) | 8,097 | 9,700 | 4,088 | 4,009 | 40 | 20 | 79,917 | 7:00 AM | 811 |
| 71 St (![D](/src/mta_od_data/bullets/D.svg)) | 8,095 | 11,813 | 4,084 | 4,011 | 0 | 0 | 44,774 | 7:00 AM | 781 |
| 20 Av (![D](/src/mta_od_data/bullets/D.svg)) | 8,074 | 10,483 | 4,067 | 4,007 | 0 | 0 | 22,998 | 5:00 PM | 759 |
| Hunters Point Av (![7](/src/mta_od_data/bullets/7.svg)) | 7,935 | 14,076 | 3,953 | 3,982 | 0 | 0 | 151,202 | 8:00 AM | 932 |
| Broadway (![G](/src/mta_od_data/bullets/G.svg)) | 7,932 | 9,602 | 4,001 | 3,930 | 0 | 0 | 55,590 | 8:00 AM | 787 |
| Smith-9 Sts (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 7,878 | 10,280 | 3,937 | 3,941 | 98 | 49 | 86,217 | 5:00 PM | 709 |
| Saratoga Av (![3](/src/mta_od_data/bullets/3.svg)) | 7,839 | 10,881 | 4,017 | 3,821 | 200 | 100 | 26,114 | 7:00 AM | 802 |
| Eastern Pkwy (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 7,834 | 8,928 | 3,858 | 3,976 | 357 | 179 | 64,429 | 6:00 PM | 741 |
| Brook Av (![6](/src/mta_od_data/bullets/6.svg)) | 7,813 | 12,229 | 4,028 | 3,785 | 0 | 0 | 61,059 | 7:00 AM | 738 |
| Lorimer St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 7,771 | 11,908 | 3,849 | 3,921 | 226 | 113 | 59,281 | 8:00 AM | 722 |
| Wilson Av (![L](/src/mta_od_data/bullets/L.svg)) | 7,746 | 9,153 | 3,850 | 3,895 | 0 | 0 | 54,767 | 5:00 PM | 640 |
| Marble Hill-225 St (![1](/src/mta_od_data/bullets/1.svg)) | 7,689 | 10,919 | 3,847 | 3,842 | 0 | 0 | 29,906 | 5:00 PM | 685 |
| 103 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 7,644 | 10,032 | 3,845 | 3,799 | 1 | 0 | 49,037 | 8:00 AM | 731 |
| Far Rockaway-Mott Av (![A](/src/mta_od_data/bullets/A.svg)) | 7,632 | 13,196 | 4,123 | 3,509 | 0 | 0 | 0 | 7:00 AM | 703 |
| Forest Av (![M](/src/mta_od_data/bullets/M.svg)) | 7,604 | 8,966 | 3,900 | 3,704 | 0 | 0 | 15,522 | 5:00 PM | 686 |
| 238 St (![1](/src/mta_od_data/bullets/1.svg)) | 7,592 | 8,993 | 3,800 | 3,792 | 92 | 46 | 9,039 | 5:00 PM | 748 |
| Rockaway Av (![3](/src/mta_od_data/bullets/3.svg)) | 7,406 | 10,165 | 3,885 | 3,521 | 702 | 351 | 21,752 | 7:00 AM | 792 |
| Beverly Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 7,318 | 8,812 | 3,781 | 3,536 | 0 | 0 | 39,729 | 7:00 AM | 685 |
| W 8 St-NY Aquarium (![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 7,281 | 9,221 | 3,636 | 3,645 | 3,106 | 1,553 | 22,552 | 5:00 PM | 648 |
| Fort Hamilton Pkwy (![D](/src/mta_od_data/bullets/D.svg)) | 7,258 | 8,441 | 3,651 | 3,607 | 0 | 0 | 51,374 | 8:00 AM | 728 |
| Westchester Sq-E Tremont Av (![6](/src/mta_od_data/bullets/6.svg)) | 7,215 | 12,765 | 3,689 | 3,526 | 0 | 0 | 16,666 | 7:00 AM | 668 |
| Neck Rd (![Q](/src/mta_od_data/bullets/Q.svg)) | 7,202 | 9,040 | 3,710 | 3,492 | 0 | 0 | 26,499 | 8:00 AM | 762 |
| 20 Av (![N](/src/mta_od_data/bullets/N.svg)) | 7,197 | 7,553 | 3,679 | 3,518 | 0 | 0 | 32,594 | 7:00 AM | 831 |
| Bergen St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 7,114 | 7,759 | 3,595 | 3,520 | 16 | 8 | 75,995 | 8:00 AM | 779 |
| 39 Av-Dutch Kills (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 7,071 | 5,700 | 3,534 | 3,537 | 0 | 0 | 90,763 | 8:00 AM | 676 |
| Knickerbocker Av (![M](/src/mta_od_data/bullets/M.svg)) | 7,063 | 9,396 | 3,709 | 3,353 | 0 | 0 | 23,420 | 8:00 AM | 645 |
| Bowery (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 7,015 | 9,096 | 3,340 | 3,675 | 0 | 0 | 44,775 | 5:00 PM | 645 |
| Crescent St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 7,003 | 9,732 | 3,504 | 3,499 | 48 | 24 | 39,949 | 7:00 AM | 596 |
| E 149 St (![6](/src/mta_od_data/bullets/6.svg)) | 6,982 | 9,672 | 3,595 | 3,388 | 0 | 0 | 51,435 | 7:00 AM | 688 |
| Mt Eden Av (![4](/src/mta_od_data/bullets/4.svg)) | 6,921 | 10,198 | 3,596 | 3,325 | 0 | 0 | 75,045 | 7:00 AM | 676 |
| 190 St (![A](/src/mta_od_data/bullets/A.svg)) | 6,879 | 10,209 | 3,438 | 3,441 | 0 | 0 | 23,535 | 8:00 AM | 665 |
| 80 St (![A](/src/mta_od_data/bullets/A.svg)) | 6,861 | 9,398 | 3,429 | 3,432 | 139 | 70 | 53,452 | 7:00 AM | 598 |
| Sutphin Blvd (![F](/src/mta_od_data/bullets/F.svg)) | 6,859 | 8,859 | 3,527 | 3,333 | 0 | 0 | 47,907 | 8:00 AM | 576 |
| Kingston Av (![3](/src/mta_od_data/bullets/3.svg)) | 6,673 | 9,348 | 3,494 | 3,180 | 0 | 0 | 35,938 | 5:00 PM | 635 |
| Howard Beach-JFK (![A](/src/mta_od_data/bullets/A.svg)) | 6,654 | 6,582 | 3,971 | 2,684 | 724 | 362 | 17,980 | 5:00 PM | 517 |
| Freeman St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 6,576 | 8,979 | 3,335 | 3,241 | 0 | 0 | 69,089 | 7:00 AM | 617 |
| 25 Av (![D](/src/mta_od_data/bullets/D.svg)) | 6,574 | 10,179 | 3,327 | 3,247 | 0 | 0 | 8,657 | 7:00 AM | 693 |
| 163 St-Amsterdam Av (![C](/src/mta_od_data/bullets/C.svg)) | 6,573 | 9,326 | 3,293 | 3,280 | 0 | 0 | 12,579 | 5:00 PM | 526 |
| 182-183 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 6,536 | 9,785 | 3,379 | 3,157 | 0 | 0 | 29,639 | 7:00 AM | 611 |
| Middle Village-Metropolitan Av (![M](/src/mta_od_data/bullets/M.svg)) | 6,525 | 7,599 | 3,372 | 3,153 | 0 | 0 | 0 | 7:00 AM | 694 |
| 174-175 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 6,495 | 10,121 | 3,362 | 3,133 | 0 | 0 | 42,095 | 8:00 AM | 577 |
| 25 St (![R](/src/mta_od_data/bullets/R.svg)) | 6,495 | 8,134 | 3,255 | 3,241 | 78 | 39 | 71,262 | 5:00 PM | 632 |
| Avenue U (![N](/src/mta_od_data/bullets/N.svg)) | 6,479 | 6,797 | 3,248 | 3,231 | 0 | 0 | 11,507 | 7:00 AM | 661 |
| Central Av (![M](/src/mta_od_data/bullets/M.svg)) | 6,445 | 9,182 | 3,356 | 3,089 | 0 | 0 | 26,537 | 8:00 AM | 606 |
| St Lawrence Av (![6](/src/mta_od_data/bullets/6.svg)) | 6,433 | 8,517 | 3,300 | 3,133 | 0 | 0 | 23,536 | 7:00 AM | 611 |
| Gun Hill Rd (![5](/src/mta_od_data/bullets/5.svg)) | 6,334 | 8,998 | 3,167 | 3,168 | 0 | 0 | 10,265 | 7:00 AM | 622 |
| Eastchester-Dyre Av (![5](/src/mta_od_data/bullets/5.svg)) | 6,304 | 10,081 | 3,254 | 3,050 | 0 | 0 | 0 | 7:00 AM | 623 |
| 65 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 6,279 | 7,800 | 3,174 | 3,105 | 14 | 7 | 68,423 | 7:00 AM | 515 |
| Pennsylvania Av (![3](/src/mta_od_data/bullets/3.svg)) | 6,212 | 9,892 | 3,145 | 3,066 | 490 | 245 | 11,931 | 7:00 AM | 590 |
| Allerton Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 6,140 | 10,712 | 3,107 | 3,034 | 0 | 0 | 32,062 | 7:00 AM | 602 |
| Ditmas Av (![F](/src/mta_od_data/bullets/F.svg)) | 6,080 | 8,125 | 3,122 | 2,958 | 0 | 0 | 27,215 | 8:00 AM | 647 |
| Beverley Rd (![Q](/src/mta_od_data/bullets/Q.svg)) | 6,052 | 6,441 | 3,086 | 2,965 | 0 | 0 | 55,217 | 8:00 AM | 573 |
| Wakefield-241 St (![2](/src/mta_od_data/bullets/2.svg)) | 6,009 | 8,926 | 3,146 | 2,862 | 0 | 0 | 0 | 7:00 AM | 592 |
| New Lots Av (![L](/src/mta_od_data/bullets/L.svg)) | 5,914 | 9,163 | 3,018 | 2,896 | 535 | 268 | 26,044 | 7:00 AM | 540 |
| President St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 5,878 | 7,676 | 2,971 | 2,907 | 2 | 1 | 78,464 | 8:00 AM | 569 |
| Broad Channel (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 5,864 | 11,489 | 2,933 | 2,931 | 5,415 | 2,707 | 15,735 | 4:00 PM | 485 |
| 75 St-Elderts Ln (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 5,710 | 6,788 | 2,871 | 2,839 | 24 | 12 | 34,907 | 7:00 AM | 594 |
| 52 St (![7](/src/mta_od_data/bullets/7.svg)) | 5,689 | 8,331 | 2,892 | 2,797 | 0 | 0 | 85,268 | 8:00 AM | 558 |
| 85 St-Forest Pkwy (![J](/src/mta_od_data/bullets/J.svg)) | 5,625 | 10,408 | 2,837 | 2,789 | 35 | 17 | 33,871 | 7:00 AM | 575 |
| 18 Av (![F](/src/mta_od_data/bullets/F.svg)) | 5,594 | 7,672 | 2,819 | 2,775 | 0 | 0 | 24,089 | 7:00 AM | 585 |
| Buhre Av (![6](/src/mta_od_data/bullets/6.svg)) | 5,593 | 7,952 | 2,867 | 2,726 | 0 | 0 | 8,769 | 7:00 AM | 644 |
| 50 St (![D](/src/mta_od_data/bullets/D.svg)) | 5,540 | 6,716 | 2,811 | 2,729 | 0 | 0 | 49,784 | 8:00 AM | 571 |
| 75 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | 5,503 | 7,667 | 2,737 | 2,766 | 56 | 28 | 94,498 | 8:00 AM | 563 |
| Avenue H (![Q](/src/mta_od_data/bullets/Q.svg)) | 5,401 | 7,049 | 2,730 | 2,670 | 0 | 0 | 43,131 | 8:00 AM | 542 |
| 233 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 5,393 | 9,638 | 2,743 | 2,650 | 0 | 0 | 9,939 | 7:00 AM | 451 |
| Nostrand Av (![3](/src/mta_od_data/bullets/3.svg)) | 5,356 | 8,511 | 2,743 | 2,613 | 0 | 0 | 40,353 | 5:00 PM | 526 |
| Flushing Av (![G](/src/mta_od_data/bullets/G.svg)) | 5,337 | 5,090 | 2,698 | 2,639 | 0 | 0 | 55,133 | 8:00 AM | 488 |
| 69 St (![7](/src/mta_od_data/bullets/7.svg)) | 4,980 | 6,490 | 2,511 | 2,469 | 0 | 0 | 80,102 | 5:00 PM | 439 |
| Chauncey St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 4,964 | 7,184 | 2,519 | 2,445 | 27 | 13 | 31,152 | 8:00 AM | 434 |
| Van Siclen Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 4,953 | 5,651 | 2,572 | 2,381 | 4 | 2 | 45,087 | 7:00 AM | 504 |
| Intervale Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 4,947 | 6,649 | 2,562 | 2,385 | 0 | 0 | 80,419 | 7:00 AM | 436 |
| Seneca Av (![M](/src/mta_od_data/bullets/M.svg)) | 4,868 | 6,748 | 2,533 | 2,336 | 0 | 0 | 22,681 | 5:00 PM | 435 |
| Van Siclen Av (![C](/src/mta_od_data/bullets/C.svg)) | 4,808 | 6,257 | 2,476 | 2,332 | 3 | 2 | 11,329 | 7:00 AM | 489 |
| Pelham Pkwy (![5](/src/mta_od_data/bullets/5.svg)) | 4,774 | 6,820 | 2,470 | 2,304 | 0 | 0 | 16,133 | 7:00 AM | 577 |
| Sutter Av (![L](/src/mta_od_data/bullets/L.svg)) | 4,773 | 7,452 | 2,416 | 2,357 | 593 | 296 | 38,587 | 7:00 AM | 421 |
| 88 St (![A](/src/mta_od_data/bullets/A.svg)) | 4,735 | 6,528 | 2,385 | 2,350 | 183 | 92 | 49,832 | 7:00 AM | 499 |
| Ocean Pkwy (![Q](/src/mta_od_data/bullets/Q.svg)) | 4,725 | 6,588 | 2,398 | 2,327 | 0 | 0 | 20,364 | 8:00 AM | 426 |
| 145 St (![3](/src/mta_od_data/bullets/3.svg)) | 4,698 | 6,619 | 2,421 | 2,278 | 0 | 0 | 4,508 | 7:00 AM | 480 |
| Longwood Av (![6](/src/mta_od_data/bullets/6.svg)) | 4,670 | 6,435 | 2,355 | 2,314 | 0 | 0 | 48,900 | 7:00 AM | 465 |
| Bay 50 St (![D](/src/mta_od_data/bullets/D.svg)) | 4,665 | 5,668 | 2,356 | 2,310 | 0 | 0 | 5,525 | 7:00 AM | 528 |
| 104 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 4,512 | 5,768 | 2,289 | 2,223 | 3 | 1 | 33,952 | 7:00 AM | 436 |
| Harlem-148 St (![3](/src/mta_od_data/bullets/3.svg)) | 4,508 | 7,309 | 2,349 | 2,159 | 0 | 0 | 0 | 7:00 AM | 422 |
| Norwood Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 4,503 | 7,312 | 2,248 | 2,255 | 85 | 43 | 41,021 | 7:00 AM | 458 |
| East 105 St (![L](/src/mta_od_data/bullets/L.svg)) | 4,463 | 7,263 | 2,292 | 2,172 | 81 | 40 | 22,082 | 7:00 AM | 449 |
| Hewes St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 4,459 | 6,960 | 2,245 | 2,214 | 52 | 26 | 62,803 | 5:00 PM | 394 |
| Kings Hwy (![F](/src/mta_od_data/bullets/F.svg)) | 4,442 | 6,933 | 2,245 | 2,197 | 0 | 0 | 13,490 | 8:00 AM | 486 |
| Cypress Av (![6](/src/mta_od_data/bullets/6.svg)) | 4,431 | 7,147 | 2,276 | 2,155 | 0 | 0 | 58,655 | 7:00 AM | 443 |
| Avenue N (![F](/src/mta_od_data/bullets/F.svg)) | 4,257 | 6,215 | 2,173 | 2,085 | 0 | 0 | 19,436 | 8:00 AM | 491 |
| 225 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 4,208 | 7,698 | 2,167 | 2,041 | 0 | 0 | 15,088 | 7:00 AM | 408 |
| 155 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 4,197 | 7,445 | 2,148 | 2,049 | 0 | 0 | 75,228 | 8:00 AM | 394 |
| Atlantic Av (![L](/src/mta_od_data/bullets/L.svg)) | 4,189 | 3,379 | 2,200 | 1,988 | 201 | 101 | 41,256 | 7:00 AM | 467 |
| Morris Park (![5](/src/mta_od_data/bullets/5.svg)) | 4,182 | 5,250 | 2,169 | 2,013 | 0 | 0 | 20,415 | 7:00 AM | 488 |
| Avenue P (![F](/src/mta_od_data/bullets/F.svg)) | 4,178 | 5,408 | 2,126 | 2,053 | 0 | 0 | 16,513 | 8:00 AM | 484 |
| Baychester Av (![5](/src/mta_od_data/bullets/5.svg)) | 4,157 | 7,961 | 2,119 | 2,038 | 5 | 2 | 6,266 | 7:00 AM | 514 |
| Nereid Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 4,148 | 7,091 | 2,146 | 2,002 | 118 | 59 | 5,949 | 7:00 AM | 431 |
| Liberty Av (![C](/src/mta_od_data/bullets/C.svg)) | 4,072 | 6,039 | 2,074 | 1,999 | 2 | 1 | 15,318 | 8:00 AM | 346 |
| Shepherd Av (![C](/src/mta_od_data/bullets/C.svg)) | 4,070 | 6,607 | 2,053 | 2,017 | 2 | 1 | 8,268 | 7:00 AM | 384 |
| Avenue X (![F](/src/mta_od_data/bullets/F.svg)) | 4,067 | 5,331 | 2,057 | 2,009 | 0 | 0 | 8,794 | 7:00 AM | 419 |
| 86 St (![N](/src/mta_od_data/bullets/N.svg)) | 4,015 | 4,744 | 2,037 | 1,978 | 116 | 58 | 8,521 | 8:00 AM | 388 |
| 111 St (![J](/src/mta_od_data/bullets/J.svg)) | 3,998 | 2,512 | 2,019 | 1,979 | 14 | 7 | 34,552 | 7:00 AM | 377 |
| 155 St (![C](/src/mta_od_data/bullets/C.svg)) | 3,957 | 5,800 | 2,007 | 1,950 | 0 | 0 | 17,655 | 8:00 AM | 334 |
| 121 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 3,939 | 4,914 | 1,987 | 1,952 | 72 | 36 | 34,673 | 6:00 PM | 339 |
| Bushwick Av-Aberdeen St (![L](/src/mta_od_data/bullets/L.svg)) | 3,911 | 4,193 | 1,946 | 1,965 | 2 | 1 | 53,767 | 5:00 PM | 311 |
| 219 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 3,905 | 6,730 | 2,049 | 1,855 | 0 | 0 | 18,966 | 7:00 AM | 415 |
| Cleveland St (![J](/src/mta_od_data/bullets/J.svg)) | 3,892 | 6,678 | 1,962 | 1,930 | 27 | 13 | 43,037 | 7:00 AM | 387 |
| Van Siclen Av (![3](/src/mta_od_data/bullets/3.svg)) | 3,886 | 6,178 | 1,992 | 1,894 | 333 | 167 | 8,139 | 7:00 AM | 372 |
| 215 St (![1](/src/mta_od_data/bullets/1.svg)) | 3,824 | 3,746 | 1,895 | 1,929 | 0 | 0 | 36,932 | 7:00 AM | 405 |
| Burke Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 3,738 | 6,688 | 1,915 | 1,823 | 0 | 0 | 29,082 | 7:00 AM | 354 |
| Bronx Park East (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 3,577 | 5,337 | 1,820 | 1,757 | 0 | 0 | 43,867 | 7:00 AM | 401 |
| Zerega Av (![6](/src/mta_od_data/bullets/6.svg)) | 3,540 | 5,367 | 1,822 | 1,718 | 0 | 0 | 23,250 | 7:00 AM | 383 |
| Alabama Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 3,428 | 4,622 | 1,749 | 1,680 | 38 | 19 | 50,656 | 7:00 AM | 321 |
| 21 St (![G](/src/mta_od_data/bullets/G.svg)) | 3,354 | 3,641 | 1,634 | 1,719 | 0 | 0 | 57,339 | 5:00 PM | 334 |
| 111 St (![A](/src/mta_od_data/bullets/A.svg)) | 3,321 | 5,384 | 1,688 | 1,633 | 0 | 0 | 10,039 | 7:00 AM | 371 |
| Avenue U (![F](/src/mta_od_data/bullets/F.svg)) | 3,215 | 4,015 | 1,619 | 1,596 | 0 | 0 | 11,609 | 7:00 AM | 345 |
| Beach 67 St (![A](/src/mta_od_data/bullets/A.svg)) | 3,203 | 6,774 | 1,615 | 1,588 | 0 | 0 | 12,702 | 7:00 AM | 287 |
| E 143 St-St Mary's St (![6](/src/mta_od_data/bullets/6.svg)) | 3,185 | 2,373 | 1,602 | 1,583 | 0 | 0 | 56,719 | 7:00 AM | 353 |
| Middletown Rd (![6](/src/mta_od_data/bullets/6.svg)) | 3,100 | 4,212 | 1,602 | 1,499 | 0 | 0 | 14,103 | 7:00 AM | 396 |
| 55 St (![D](/src/mta_od_data/bullets/D.svg)) | 3,026 | 4,379 | 1,532 | 1,495 | 0 | 0 | 49,743 | 8:00 AM | 332 |
| Park Pl (![S](/src/mta_od_data/bullets/S.svg)) | 2,795 | 3,426 | 1,438 | 1,357 | 0 | 0 | 7,830 | 8:00 AM | 277 |
| 104 St (![A](/src/mta_od_data/bullets/A.svg)) | 2,785 | 3,763 | 1,425 | 1,360 | 0 | 0 | 13,301 | 7:00 AM | 280 |
| Whitlock Av (![6](/src/mta_od_data/bullets/6.svg)) | 2,661 | 3,946 | 1,361 | 1,301 | 0 | 0 | 44,152 | 7:00 AM | 274 |
| Neptune Av (![F](/src/mta_od_data/bullets/F.svg)) | 2,479 | 3,098 | 1,235 | 1,244 | 0 | 0 | 7,705 | 7:00 AM | 272 |
| Avenue I (![F](/src/mta_od_data/bullets/F.svg)) | 2,454 | 4,114 | 1,238 | 1,216 | 0 | 0 | 23,537 | 8:00 AM | 255 |
| Beach 60 St (![A](/src/mta_od_data/bullets/A.svg)) | 2,414 | 6,332 | 1,234 | 1,179 | 0 | 0 | 10,911 | 7:00 AM | 220 |
| Beach 25 St (![A](/src/mta_od_data/bullets/A.svg)) | 2,128 | 5,512 | 1,099 | 1,028 | 0 | 0 | 7,487 | 7:00 AM | 216 |
| Cypress Hills (![J](/src/mta_od_data/bullets/J.svg)) | 1,898 | 4,676 | 968 | 930 | 27 | 14 | 37,611 | 7:00 AM | 197 |
| Bay Pkwy (![F](/src/mta_od_data/bullets/F.svg)) | 1,774 | 2,591 | 892 | 882 | 0 | 0 | 22,753 | 7:00 AM | 201 |
| Aqueduct-N Conduit Av (![A](/src/mta_od_data/bullets/A.svg)) | 1,728 | 3,058 | 874 | 854 | 338 | 169 | 23,838 | 5:00 PM | 182 |
| Beach 90 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 1,120 | 2,677 | 554 | 566 | 0 | 0 | 2,055 | 7:00 AM | 102 |
| Rockaway Park-Beach 116 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 1,107 | 1,802 | 616 | 491 | 0 | 0 | 0 | 7:00 AM | 95 |
| Beach 36 St (![A](/src/mta_od_data/bullets/A.svg)) | 1,096 | 3,032 | 564 | 532 | 0 | 0 | 9,397 | 7:00 AM | 111 |
| Aqueduct Racetrack (![A](/src/mta_od_data/bullets/A.svg)) | 1,050 | 3,402 | 501 | 550 | 0 | 0 | 13,294 | 5:00 PM | 103 |
| Beach 44 St (![A](/src/mta_od_data/bullets/A.svg)) | 1,023 | 2,197 | 530 | 494 | 0 | 0 | 10,301 | 7:00 AM | 97 |
| Beach 98 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 619 | 1,314 | 317 | 303 | 0 | 0 | 1,498 | 7:00 AM | 56 |
| Beach 105 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 420 | 640 | 212 | 208 | 0 | 0 | 1,103 | 7:00 AM | 48 |

Some rows combine complexes that riders can walk between without paying another fare: Times Sq-42 St/PABT/Bryant Pk/5 Av (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![7](/src/mta_od_data/bullets/7.svg) ![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg) ![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![S](/src/mta_od_data/bullets/S.svg) ![W](/src/mta_od_data/bullets/W.svg)) combines Times Sq-42 St/PABT (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![7](/src/mta_od_data/bullets/7.svg) ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![S](/src/mta_od_data/bullets/S.svg) ![W](/src/mta_od_data/bullets/W.svg)) and 42 St-Bryant Pk/5 Av (![7](/src/mta_od_data/bullets/7.svg) ![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)). Each of those complexes also has its own row. In a combined row, a rider who stays on a train that stops at more than one of its complexes counts once at each.

</details>

## Charts

### Riders On and Off by Complex

<details open>
<summary>Chart</summary>

![Riders On and Off by Complex](by_complex-riders.svg)

</details>
