# Ridership by Station

This report counts the riders getting on and off trains at each station.
It also counts riders changing trains there, and riders staying on trains that stop there.

The figures are averages per weekday, including fare evaders, over 22 weekdays from 2025-09-16 to 2025-09-22.
The MTA's origin-destination (OD) data estimates how many riders travel between each pair of stations, and `mta-od-data raptor assign-range` works out which trains they take.
The Sep 2025 column shows the riders in the OD data for these dates, without scaling.
The 2019 column scales the OD data for these dates to match the station entries counted in 2019.

- On + Off: riders getting on or off trains. A rider changing trains counts both getting off and getting on.
- Only On + Off is shown for every way of counting riders. The other columns use the Sep 2025 riders.
- Transfers On + Off: the part of On + Off that is transfers, meaning every time getting on except the first of a rider's trip, and every time getting off except the last.
- Riders Transferring: riders changing from one train to another. Each change counts once, though it is both an off and an on. If a rider gets off in one place and walks to get on in another, the change counts in both.
- Staying On: riders who stay on a train that stops there.
- Peak Hour: the hour with the most riders getting on or off, by the Sep 2025 figures. It is labeled with the time it starts.
- On + Off in Peak Hour: the riders getting on or off in that hour.

Produced by `mta-od-data ridership --by station --month 2025-09 --markdown-out src/mta_od_data/ridership/2025-09/by_station.md`.

## Table

<details>
<summary>Table</summary>

| Station | On + Off, Sep 2025 | On + Off, 2019 | On, Sep 2025 | Off, Sep 2025 | Transfers On + Off, Sep 2025 | Riders Transferring, Sep 2025 | Staying On, Sep 2025 | Peak Hour | On + Off in Peak Hour, Sep 2025 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| Grand Central-42 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | 354,220 | 465,202 | 173,425 | 180,796 | 183,609 | 144,359 | 277,355 | 8:00 AM | 38,818 |
| Times Sq-42 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 337,328 | 449,238 | 167,971 | 169,357 | 252,838 | 240,896 | 188,595 | 5:00 PM | 33,780 |
| Jackson Hts-Roosevelt Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 302,530 | 368,557 | 155,825 | 146,705 | 218,025 | 158,964 | 201,785 | 5:00 PM | 29,704 |
| 14 St-Union Sq (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | 268,475 | 348,611 | 128,989 | 139,485 | 190,354 | 160,132 | 271,270 | 5:00 PM | 28,113 |
| Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 216,476 | 281,241 | 106,633 | 109,842 | 124,445 | 122,873 | 162,904 | 5:00 PM | 21,565 |
| 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 205,752 | 263,821 | 105,021 | 100,731 | 137,147 | 126,974 | 175,710 | 5:00 PM | 19,786 |
| 14 St-Union Sq (![L](/src/mta_od_data/bullets/L.svg)) | 184,353 | 213,957 | 92,519 | 91,834 | 152,204 | 152,204 | 86,882 | 5:00 PM | 17,885 |
| 125 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | 180,514 | 259,101 | 90,753 | 89,761 | 138,151 | 69,076 | 206,295 | 7:00 AM | 18,496 |
| 59 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | 174,367 | 230,333 | 83,017 | 91,351 | 114,689 | 105,037 | 332,588 | 5:00 PM | 18,375 |
| Jay St-MetroTech (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![F](/src/mta_od_data/bullets/F.svg)) | 172,692 | 231,237 | 86,132 | 86,560 | 116,473 | 78,636 | 202,868 | 5:00 PM | 16,995 |
| 59 St-Columbus Circle (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 169,411 | 225,929 | 85,514 | 83,897 | 88,500 | 62,325 | 224,339 | 5:00 PM | 15,028 |
| 96 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 169,225 | 224,770 | 84,596 | 84,629 | 107,874 | 53,937 | 197,224 | 8:00 AM | 17,338 |
| 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 166,041 | 235,518 | 79,622 | 86,418 | 76,371 | 71,381 | 258,661 | 5:00 PM | 18,212 |
| 42 St-PABT (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 165,262 | 219,841 | 82,796 | 82,466 | 73,064 | 64,176 | 199,562 | 5:00 PM | 18,564 |
| 34 St-Herald Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 160,373 | 224,467 | 82,640 | 77,732 | 71,140 | 68,766 | 218,523 | 5:00 PM | 16,791 |
| Grand Central-42 St (![7](/src/mta_od_data/bullets/7.svg)) | 152,821 | 187,721 | 75,281 | 77,540 | 88,267 | 88,267 | 109,700 | 5:00 PM | 16,404 |
| Lexington Av/63 St (![M](/src/mta_od_data/bullets/M.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 152,554 | 198,114 | 78,373 | 74,181 | 116,591 | 79,654 | 199,877 | 5:00 PM | 16,192 |
| Times Sq-42 St (![7](/src/mta_od_data/bullets/7.svg)) | 146,678 | 177,815 | 79,877 | 66,802 | 112,135 | 112,123 | 29,332 | 5:00 PM | 14,580 |
| 34 St-Penn Station (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 144,595 | 184,848 | 73,954 | 70,640 | 2,931 | 1,465 | 193,361 | 5:00 PM | 15,235 |
| Atlantic Av (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 144,263 | 179,087 | 70,319 | 73,944 | 113,707 | 88,544 | 149,402 | 8:00 AM | 15,491 |
| W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 144,242 | 183,814 | 74,956 | 69,286 | 91,790 | 80,914 | 238,487 | 5:00 PM | 16,213 |
| 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 141,218 | 191,461 | 69,328 | 71,890 | 42,078 | 21,039 | 273,177 | 5:00 PM | 16,277 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 133,164 | 171,516 | 66,336 | 66,828 | 100,654 | 50,327 | 234,274 | 8:00 AM | 16,010 |
| 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 130,492 | 171,969 | 68,073 | 62,419 | 54,346 | 52,269 | 284,630 | 5:00 PM | 14,236 |
| Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 130,273 | 162,896 | 63,448 | 66,825 | 79,388 | 58,580 | 252,202 | 8:00 AM | 13,386 |
| 34 St-Penn Station (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 129,989 | 191,364 | 66,068 | 63,921 | 6,264 | 3,132 | 261,626 | 5:00 PM | 13,959 |
| 86 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | 129,321 | 160,755 | 64,028 | 65,292 | 47,078 | 23,539 | 282,065 | 8:00 AM | 13,749 |
| 74 St-Broadway (![7](/src/mta_od_data/bullets/7.svg)) | 119,237 | 136,519 | 56,033 | 63,204 | 100,664 | 100,284 | 134,131 | 5:00 PM | 10,586 |
| 14 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 117,242 | 152,697 | 59,566 | 57,676 | 81,000 | 65,052 | 218,622 | 5:00 PM | 11,871 |
| Atlantic Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 117,084 | 152,830 | 63,722 | 53,362 | 88,861 | 86,374 | 131,743 | 8:00 AM | 10,903 |
| 72 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 116,774 | 150,048 | 57,854 | 58,920 | 48,575 | 24,287 | 275,449 | 5:00 PM | 10,895 |
| Fulton St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 116,191 | 161,536 | 56,086 | 60,105 | 46,883 | 46,883 | 135,086 | 5:00 PM | 12,230 |
| 51 St (![6](/src/mta_od_data/bullets/6.svg)) | 113,169 | 152,304 | 60,159 | 53,011 | 58,284 | 58,102 | 117,092 | 8:00 AM | 11,720 |
| W 4 St-Wash Sq (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 107,262 | 139,011 | 49,681 | 57,581 | 73,488 | 71,763 | 157,304 | 5:00 PM | 10,846 |
| Lexington Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | 106,807 | 142,516 | 49,118 | 57,689 | 57,975 | 57,947 | 170,923 | 8:00 AM | 10,902 |
| Flushing-Main St (![7](/src/mta_od_data/bullets/7.svg)) | 106,366 | 125,335 | 54,030 | 52,336 | 0 | 0 | 0 | 5:00 PM | 9,370 |
| Chambers St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 106,009 | 140,274 | 52,423 | 53,586 | 70,199 | 35,100 | 164,576 | 5:00 PM | 12,889 |
| DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 104,819 | 133,642 | 52,318 | 52,501 | 63,336 | 31,668 | 193,481 | 8:00 AM | 10,887 |
| Fulton St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 103,529 | 144,872 | 52,134 | 51,395 | 56,636 | 56,636 | 125,141 | 5:00 PM | 10,501 |
| 14 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 98,360 | 117,873 | 48,779 | 49,581 | 43,211 | 41,810 | 182,855 | 5:00 PM | 10,056 |
| Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 97,914 | 124,909 | 49,267 | 48,647 | 66,817 | 65,106 | 93,155 | 5:00 PM | 9,930 |
| Hoyt-Schermerhorn Sts (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 93,873 | 116,618 | 46,785 | 47,089 | 71,773 | 35,887 | 193,620 | 5:00 PM | 8,641 |
| Queensboro Plaza (![7](/src/mta_od_data/bullets/7.svg)) | 84,930 | 100,282 | 40,650 | 44,281 | 68,841 | 62,164 | 147,949 | 8:00 AM | 7,292 |
| 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 84,706 | 108,251 | 41,286 | 43,420 | 23,876 | 11,938 | 194,369 | 5:00 PM | 8,200 |
| 59 St-Columbus Circle (![1](/src/mta_od_data/bullets/1.svg)) | 84,437 | 111,781 | 40,041 | 44,396 | 36,222 | 36,186 | 120,562 | 5:00 PM | 8,153 |
| Forest Hills-71 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 80,642 | 105,607 | 40,381 | 40,261 | 30,431 | 15,216 | 169,089 | 8:00 AM | 7,723 |
| Franklin Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 75,548 | 101,468 | 36,854 | 38,694 | 48,189 | 26,755 | 132,730 | 8:00 AM | 8,645 |
| 125 St (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 73,614 | 103,005 | 36,945 | 36,669 | 28,734 | 14,367 | 187,172 | 5:00 PM | 7,026 |
| 6 Av (![L](/src/mta_od_data/bullets/L.svg)) | 72,678 | 85,950 | 36,043 | 36,635 | 51,317 | 51,317 | 62,115 | 5:00 PM | 7,314 |
| Sutphin Blvd-Archer Av-JFK (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 71,508 | 79,598 | 38,503 | 33,005 | 22,592 | 11,296 | 56,854 | 5:00 PM | 7,457 |
| 8 Av (![L](/src/mta_od_data/bullets/L.svg)) | 71,309 | 82,135 | 34,901 | 36,408 | 40,409 | 40,409 | 0 | 5:00 PM | 7,027 |
| 36 St (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 70,648 | 82,230 | 35,243 | 35,405 | 42,406 | 21,203 | 179,618 | 5:00 PM | 7,157 |
| Queensboro Plaza (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 66,203 | 78,308 | 34,597 | 31,607 | 55,795 | 55,641 | 76,411 | 8:00 AM | 6,443 |
| Bedford Av (![L](/src/mta_od_data/bullets/L.svg)) | 64,914 | 58,670 | 31,764 | 33,150 | 0 | 0 | 168,403 | 6:00 PM | 6,504 |
| Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 64,907 | 85,045 | 28,991 | 35,916 | 46,552 | 46,552 | 129,073 | 5:00 PM | 6,021 |
| Queens Plaza (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 64,681 | 75,675 | 32,305 | 32,375 | 32,620 | 16,310 | 234,385 | 8:00 AM | 7,901 |
| Brooklyn Bridge-City Hall (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | 64,322 | 91,244 | 32,882 | 31,440 | 20,764 | 13,830 | 215,593 | 5:00 PM | 6,050 |
| Bleecker St (![6](/src/mta_od_data/bullets/6.svg)) | 63,710 | 79,076 | 32,165 | 31,545 | 37,771 | 37,771 | 43,438 | 5:00 PM | 6,405 |
| Broadway Junction (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 62,872 | 86,237 | 30,894 | 31,978 | 55,441 | 51,722 | 76,799 | 7:00 AM | 6,063 |
| Court Sq (![G](/src/mta_od_data/bullets/G.svg)) | 62,256 | 71,719 | 31,375 | 30,881 | 55,191 | 55,191 | 0 | 5:00 PM | 5,681 |
| Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 61,509 | 79,645 | 29,221 | 32,288 | 16,603 | 16,421 | 155,861 | 5:00 PM | 6,210 |
| Jamaica Center (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 59,896 | 85,168 | 31,134 | 28,762 | 10,002 | 5,001 | 0 | 7:00 AM | 5,517 |
| Court Sq-23 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | 58,789 | 70,879 | 28,949 | 29,839 | 33,243 | 33,239 | 205,129 | 5:00 PM | 6,266 |
| Lorimer St (![L](/src/mta_od_data/bullets/L.svg)) | 58,211 | 63,566 | 29,680 | 28,531 | 36,002 | 36,002 | 146,077 | 5:00 PM | 5,491 |
| 50 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 57,911 | 69,180 | 28,866 | 29,045 | 17,134 | 8,567 | 155,696 | 6:00 PM | 4,721 |
| 14 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 57,387 | 71,310 | 26,887 | 30,500 | 31,746 | 31,746 | 123,924 | 5:00 PM | 5,857 |
| 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) | 56,683 | 70,527 | 28,204 | 28,479 | 1,075 | 537 | 74,174 | 8:00 AM | 5,909 |
| 149 St-Hostos (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 56,181 | 83,646 | 27,044 | 29,138 | 46,644 | 37,694 | 111,924 | 5:00 PM | 5,546 |
| Kew Gardens-Union Tpke (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | 55,246 | 77,013 | 27,669 | 27,577 | 15,643 | 7,821 | 142,828 | 8:00 AM | 6,148 |
| Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) | 55,194 | 72,080 | 27,112 | 28,083 | 40,799 | 40,799 | 28,501 | 5:00 PM | 5,807 |
| 161 St-Yankee Stadium (![4](/src/mta_od_data/bullets/4.svg)) | 53,090 | 74,732 | 25,195 | 27,895 | 25,718 | 25,718 | 89,585 | 5:00 PM | 4,747 |
| 5 Av (![7](/src/mta_od_data/bullets/7.svg)) | 53,058 | 66,106 | 25,669 | 27,389 | 25,459 | 25,459 | 143,916 | 5:00 PM | 5,908 |
| Crown Hts-Utica Av (![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg)) | 52,071 | 73,034 | 27,476 | 24,596 | 15,537 | 7,768 | 30,208 | 8:00 AM | 5,339 |
| Myrtle-Wyckoff Avs (![L](/src/mta_od_data/bullets/L.svg)) | 51,438 | 57,050 | 26,190 | 25,248 | 17,922 | 17,922 | 62,272 | 5:00 PM | 4,319 |
| Junction Blvd (![7](/src/mta_od_data/bullets/7.svg)) | 50,742 | 51,252 | 25,771 | 24,971 | 4,113 | 2,057 | 164,263 | 7:00 AM | 5,168 |
| 23 St-Baruch College (![6](/src/mta_od_data/bullets/6.svg)) | 50,675 | 72,232 | 25,109 | 25,566 | 0 | 0 | 115,767 | 5:00 PM | 4,940 |
| Court Sq (![7](/src/mta_od_data/bullets/7.svg)) | 50,633 | 56,956 | 24,966 | 25,667 | 34,033 | 34,033 | 146,873 | 5:00 PM | 5,068 |
| Grand Central-42 St (![S](/src/mta_od_data/bullets/S.svg)) | 50,585 | 67,851 | 31,420 | 19,165 | 16,849 | 16,846 | 0 | 5:00 PM | 5,840 |
| Times Sq-42 St (![S](/src/mta_od_data/bullets/S.svg)) | 50,585 | 67,851 | 19,165 | 31,420 | 32,855 | 32,855 | 0 | 5:00 PM | 6,007 |
| 168 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 50,546 | 64,051 | 26,629 | 23,917 | 24,305 | 22,371 | 55,499 | 8:00 AM | 4,650 |
| 59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 50,403 | 57,710 | 25,411 | 24,992 | 27,357 | 13,679 | 93,013 | 7:00 AM | 5,838 |
| 1 Av (![L](/src/mta_od_data/bullets/L.svg)) | 50,388 | 42,237 | 24,909 | 25,479 | 0 | 0 | 200,921 | 5:00 PM | 4,712 |
| Delancey St-Essex St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 50,367 | 62,885 | 26,293 | 24,074 | 25,735 | 20,100 | 77,008 | 5:00 PM | 5,671 |
| Chambers St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 50,255 | 75,180 | 24,874 | 25,381 | 8,451 | 8,451 | 139,007 | 5:00 PM | 5,659 |
| 34 St-Hudson Yards (![7](/src/mta_od_data/bullets/7.svg)) | 49,740 | 42,098 | 24,527 | 25,213 | 0 | 0 | 0 | 5:00 PM | 5,981 |
| 77 St (![6](/src/mta_od_data/bullets/6.svg)) | 49,111 | 57,273 | 24,588 | 24,522 | 49 | 24 | 114,929 | 8:00 AM | 5,384 |
| Broadway Junction (![L](/src/mta_od_data/bullets/L.svg)) | 49,012 | 64,733 | 25,182 | 23,830 | 45,118 | 45,074 | 28,562 | 7:00 AM | 4,384 |
| 23 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 48,940 | 65,104 | 24,191 | 24,748 | 0 | 0 | 133,806 | 5:00 PM | 5,504 |
| Fulton St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 48,343 | 68,772 | 24,985 | 23,357 | 16,848 | 16,848 | 95,899 | 5:00 PM | 4,775 |
| 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 48,088 | 51,741 | 23,670 | 24,419 | 182 | 91 | 109,887 | 5:00 PM | 4,964 |
| 68 St-Hunter College (![6](/src/mta_od_data/bullets/6.svg)) | 47,925 | 58,448 | 23,427 | 24,499 | 237 | 119 | 141,936 | 8:00 AM | 4,723 |
| 33 St (![6](/src/mta_od_data/bullets/6.svg)) | 47,608 | 66,807 | 23,884 | 23,724 | 0 | 0 | 132,354 | 5:00 PM | 4,891 |
| Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 47,286 | 61,334 | 23,485 | 23,801 | 12,193 | 6,096 | 53,951 | 8:00 AM | 4,437 |
| Broadway Junction (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 45,796 | 62,170 | 22,933 | 22,863 | 43,613 | 43,594 | 23,292 | 5:00 PM | 4,123 |
| Metropolitan Av (![G](/src/mta_od_data/bullets/G.svg)) | 45,705 | 50,393 | 21,978 | 23,727 | 36,002 | 36,002 | 41,909 | 6:00 PM | 4,129 |
| 161 St-Yankee Stadium (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 45,346 | 65,463 | 24,042 | 21,304 | 25,718 | 25,718 | 51,144 | 5:00 PM | 4,052 |
| Delancey St-Essex St (![F](/src/mta_od_data/bullets/F.svg)) | 44,020 | 51,754 | 20,269 | 23,751 | 14,465 | 14,465 | 111,395 | 5:00 PM | 4,169 |
| 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) | 43,915 | 57,413 | 22,183 | 21,732 | 49 | 24 | 31,876 | 8:00 AM | 5,135 |
| 145 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 43,268 | 62,084 | 21,400 | 21,868 | 23,773 | 20,713 | 76,569 | 8:00 AM | 4,974 |
| 50 St (![1](/src/mta_od_data/bullets/1.svg)) | 43,246 | 57,330 | 21,377 | 21,869 | 0 | 0 | 145,443 | 5:00 PM | 4,851 |
| Park Pl (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 42,942 | 62,839 | 21,412 | 21,531 | 9,675 | 9,671 | 116,674 | 5:00 PM | 4,913 |
| Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 42,684 | 55,885 | 20,924 | 21,760 | 357 | 178 | 103,924 | 5:00 PM | 3,961 |
| Myrtle Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 42,480 | 56,153 | 21,420 | 21,060 | 21,503 | 10,752 | 67,714 | 8:00 AM | 5,821 |
| Bowling Green (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 41,535 | 65,138 | 20,593 | 20,942 | 124 | 62 | 102,259 | 8:00 AM | 4,604 |
| 5 Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | 41,498 | 71,559 | 20,291 | 21,207 | 8,200 | 4,100 | 193,561 | 5:00 PM | 5,911 |
| Coney Island-Stillwell Av (![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 41,271 | 49,451 | 21,164 | 20,107 | 17,358 | 8,679 | 0 | 8:00 AM | 3,451 |
| 145 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 40,981 | 57,404 | 20,838 | 20,144 | 21,407 | 19,529 | 88,700 | 8:00 AM | 3,729 |
| 149 St-Hostos (![4](/src/mta_od_data/bullets/4.svg)) | 39,198 | 58,178 | 20,720 | 18,478 | 28,752 | 28,748 | 105,558 | 4:00 PM | 3,524 |
| Canal St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 39,106 | 57,705 | 19,028 | 20,078 | 6,084 | 3,042 | 171,926 | 5:00 PM | 4,312 |
| Mets-Willets Point (![7](/src/mta_od_data/bullets/7.svg)) | 38,764 | 35,832 | 19,268 | 19,497 | 15,140 | 7,570 | 97,478 | 2:00 PM | 4,104 |
| 23 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 38,684 | 54,480 | 19,180 | 19,504 | 47 | 24 | 122,971 | 5:00 PM | 3,747 |
| 3 Av-149 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 37,821 | 56,651 | 19,357 | 18,464 | 6,046 | 3,023 | 113,451 | 7:00 AM | 5,174 |
| Nevins St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 37,407 | 50,482 | 18,675 | 18,732 | 20,573 | 10,286 | 173,027 | 6:00 PM | 3,686 |
| 61 St-Woodside (![7](/src/mta_od_data/bullets/7.svg)) | 36,347 | 45,622 | 18,315 | 18,033 | 4,970 | 2,485 | 163,012 | 8:00 AM | 3,339 |
| 103 St-Corona Plaza (![7](/src/mta_od_data/bullets/7.svg)) | 35,486 | 39,101 | 18,368 | 17,118 | 0 | 0 | 105,061 | 7:00 AM | 3,242 |
| 66 St-Lincoln Center (![1](/src/mta_od_data/bullets/1.svg)) | 35,418 | 50,209 | 17,497 | 17,920 | 7 | 3 | 136,277 | 8:00 AM | 3,212 |
| 28 St (![6](/src/mta_od_data/bullets/6.svg)) | 35,033 | 43,248 | 17,569 | 17,464 | 0 | 0 | 131,097 | 5:00 PM | 3,512 |
| 4 Av-9 St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 34,473 | 41,648 | 17,832 | 16,641 | 22,174 | 22,114 | 68,842 | 8:00 AM | 3,156 |
| 23 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 34,372 | 52,688 | 16,747 | 17,625 | 0 | 0 | 74,439 | 5:00 PM | 3,690 |
| Nostrand Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 34,355 | 43,790 | 17,351 | 17,003 | 3,481 | 1,740 | 147,461 | 6:00 PM | 3,215 |
| Wall St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 34,278 | 56,187 | 16,750 | 17,527 | 0 | 0 | 85,749 | 5:00 PM | 4,140 |
| 168 St-Washington Hts (![1](/src/mta_od_data/bullets/1.svg)) | 33,605 | 43,728 | 15,286 | 18,319 | 20,436 | 20,436 | 58,147 | 4:00 PM | 2,992 |
| Utica Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 33,571 | 46,763 | 16,869 | 16,702 | 7,770 | 3,885 | 122,348 | 8:00 AM | 3,562 |
| 90 St-Elmhurst Av (![7](/src/mta_od_data/bullets/7.svg)) | 33,465 | 36,059 | 16,697 | 16,768 | 11 | 6 | 156,631 | 5:00 PM | 2,754 |
| Borough Hall (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 33,303 | 50,051 | 15,765 | 17,538 | 4,788 | 4,788 | 93,819 | 8:00 AM | 4,016 |
| Vernon Blvd-Jackson Av (![7](/src/mta_od_data/bullets/7.svg)) | 32,995 | 35,475 | 16,400 | 16,595 | 17 | 8 | 161,896 | 8:00 AM | 3,727 |
| 4 Av-9 St (![R](/src/mta_od_data/bullets/R.svg)) | 32,633 | 39,618 | 15,556 | 17,077 | 22,077 | 22,066 | 68,789 | 8:00 AM | 2,810 |
| Grand Av-Newtown (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 32,539 | 39,980 | 16,265 | 16,274 | 0 | 0 | 68,417 | 7:00 AM | 3,193 |
| Woodhaven Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 32,503 | 44,882 | 16,229 | 16,275 | 0 | 0 | 45,583 | 5:00 PM | 3,010 |
| 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) | 31,876 | 43,063 | 16,174 | 15,702 | 0 | 0 | 0 | 8:00 AM | 3,641 |
| 8 St-NYU (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 31,621 | 40,601 | 15,432 | 16,189 | 38 | 19 | 52,661 | 5:00 PM | 3,180 |
| E 180 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 31,559 | 43,998 | 15,937 | 15,622 | 18,060 | 9,030 | 64,589 | 7:00 AM | 3,900 |
| 96 St (![6](/src/mta_od_data/bullets/6.svg)) | 31,210 | 38,803 | 15,686 | 15,524 | 55 | 27 | 91,999 | 8:00 AM | 3,579 |
| Flatbush Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 31,190 | 43,167 | 16,030 | 15,160 | 0 | 0 | 0 | 8:00 AM | 3,059 |
| 2 Av (![F](/src/mta_od_data/bullets/F.svg)) | 31,039 | 39,409 | 15,069 | 15,970 | 0 | 0 | 129,890 | 5:00 PM | 2,778 |
| 116 St-Columbia (![1](/src/mta_od_data/bullets/1.svg)) | 31,010 | 39,534 | 15,393 | 15,617 | 0 | 0 | 108,916 | 5:00 PM | 3,104 |
| WTC Cortlandt (![1](/src/mta_od_data/bullets/1.svg)) | 30,889 | 31,041 | 15,502 | 15,387 | 0 | 0 | 34,822 | 5:00 PM | 3,703 |
| Prospect Park (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 30,590 | 40,913 | 15,290 | 15,300 | 13,377 | 6,688 | 140,017 | 8:00 AM | 2,910 |
| 86 St (![1](/src/mta_od_data/bullets/1.svg)) | 30,372 | 39,782 | 15,148 | 15,225 | 33 | 17 | 115,036 | 8:00 AM | 3,016 |
| Spring St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | 30,251 | 35,835 | 14,631 | 15,620 | 0 | 0 | 81,504 | 5:00 PM | 3,201 |
| Jamaica-179 St (![F](/src/mta_od_data/bullets/F.svg)) | 30,241 | 45,381 | 15,543 | 14,698 | 12 | 6 | 0 | 7:00 AM | 3,103 |
| Wall St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 30,093 | 45,558 | 14,885 | 15,208 | 0 | 0 | 129,719 | 8:00 AM | 3,506 |
| Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 29,542 | 44,044 | 14,318 | 15,224 | 4,982 | 4,298 | 23,348 | 5:00 PM | 3,029 |
| 57 St (![M](/src/mta_od_data/bullets/M.svg)) | 28,887 | 34,837 | 13,957 | 14,930 | 659 | 329 | 122,439 | 5:00 PM | 2,811 |
| Astor Pl (![6](/src/mta_od_data/bullets/6.svg)) | 28,588 | 38,780 | 14,043 | 14,545 | 0 | 0 | 90,938 | 5:00 PM | 2,620 |
| 46 St-Bliss St (![7](/src/mta_od_data/bullets/7.svg)) | 28,184 | 32,253 | 14,028 | 14,156 | 1,498 | 749 | 178,055 | 8:00 AM | 2,444 |
| Bergen St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 28,032 | 33,240 | 14,061 | 13,970 | 6,517 | 3,258 | 108,602 | 5:00 PM | 2,806 |
| Canal St (![6](/src/mta_od_data/bullets/6.svg)) | 27,928 | 37,249 | 15,345 | 12,583 | 11,106 | 11,088 | 13,137 | 5:00 PM | 2,714 |
| 5 Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 27,528 | 36,227 | 13,375 | 14,153 | 609 | 305 | 108,747 | 5:00 PM | 2,824 |
| Houston St (![1](/src/mta_od_data/bullets/1.svg)) | 27,285 | 35,292 | 13,262 | 14,023 | 20 | 10 | 53,850 | 5:00 PM | 2,997 |
| 82 St-Jackson Hts (![7](/src/mta_od_data/bullets/7.svg)) | 27,020 | 34,722 | 13,464 | 13,556 | 40 | 20 | 177,152 | 4:00 PM | 2,350 |
| East Broadway (![F](/src/mta_od_data/bullets/F.svg)) | 26,789 | 31,829 | 13,144 | 13,645 | 0 | 0 | 109,952 | 5:00 PM | 2,377 |
| Canal St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 26,427 | 35,656 | 13,279 | 13,148 | 15,689 | 15,689 | 29,859 | 5:00 PM | 2,417 |
| 111 St (![7](/src/mta_od_data/bullets/7.svg)) | 26,363 | 27,089 | 13,261 | 13,102 | 0 | 0 | 86,839 | 7:00 AM | 2,598 |
| South Ferry (![1](/src/mta_od_data/bullets/1.svg)) | 26,270 | 38,832 | 13,816 | 12,453 | 3,614 | 3,614 | 0 | 5:00 PM | 2,928 |
| Astoria-Ditmars Blvd (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 26,205 | 40,000 | 13,256 | 12,949 | 0 | 0 | 0 | 8:00 AM | 2,543 |
| York St (![F](/src/mta_od_data/bullets/F.svg)) | 26,039 | 28,702 | 12,753 | 13,286 | 0 | 0 | 100,170 | 5:00 PM | 2,749 |
| Parkchester (![6](/src/mta_od_data/bullets/6.svg)) | 25,887 | 41,489 | 13,180 | 12,708 | 3,899 | 1,949 | 33,970 | 7:00 AM | 2,808 |
| Church Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 25,602 | 42,097 | 12,895 | 12,706 | 1,522 | 761 | 118,793 | 8:00 AM | 2,494 |
| Brighton Beach (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 25,277 | 34,296 | 12,933 | 12,344 | 6,417 | 3,209 | 20,127 | 7:00 AM | 2,327 |
| 79 St (![1](/src/mta_od_data/bullets/1.svg)) | 25,191 | 31,855 | 12,590 | 12,600 | 38 | 19 | 130,374 | 5:00 PM | 2,399 |
| Canarsie-Rockaway Pkwy (![L](/src/mta_od_data/bullets/L.svg)) | 24,619 | 35,205 | 12,846 | 11,773 | 9 | 5 | 0 | 7:00 AM | 2,553 |
| Newkirk Plaza (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 24,273 | 32,724 | 12,252 | 12,021 | 7,019 | 3,509 | 93,066 | 8:00 AM | 2,601 |
| Fulton St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 23,803 | 33,227 | 11,626 | 12,178 | 13,187 | 13,187 | 8,672 | 5:00 PM | 2,229 |
| 30 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 23,739 | 38,558 | 12,086 | 11,654 | 0 | 0 | 43,297 | 8:00 AM | 2,463 |
| Carroll St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 23,607 | 27,764 | 11,907 | 11,700 | 1,071 | 535 | 93,923 | 8:00 AM | 2,634 |
| 63 Dr-Rego Park (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 23,548 | 33,732 | 11,881 | 11,666 | 0 | 0 | 32,311 | 8:00 AM | 2,247 |
| Marcy Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 23,293 | 33,332 | 11,694 | 11,599 | 1,258 | 629 | 89,804 | 8:00 AM | 2,487 |
| 125 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 23,235 | 32,159 | 11,550 | 11,685 | 307 | 153 | 81,858 | 5:00 PM | 2,173 |
| Elmhurst Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 23,050 | 26,614 | 11,593 | 11,457 | 0 | 0 | 93,463 | 7:00 AM | 2,100 |
| Myrtle-Wyckoff Avs (![M](/src/mta_od_data/bullets/M.svg)) | 22,947 | 27,134 | 11,306 | 11,641 | 17,922 | 17,922 | 16,238 | 5:00 PM | 1,914 |
| 81 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 22,912 | 28,657 | 11,263 | 11,649 | 0 | 0 | 78,770 | 5:00 PM | 2,483 |
| 28 St (![1](/src/mta_od_data/bullets/1.svg)) | 22,910 | 32,699 | 11,244 | 11,666 | 0 | 0 | 96,012 | 5:00 PM | 2,349 |
| 116 St (![6](/src/mta_od_data/bullets/6.svg)) | 22,793 | 31,608 | 11,661 | 11,131 | 302 | 151 | 69,894 | 8:00 AM | 2,217 |
| 23 St (![1](/src/mta_od_data/bullets/1.svg)) | 22,747 | 32,429 | 11,116 | 11,631 | 0 | 0 | 86,534 | 5:00 PM | 2,209 |
| DeKalb Av (![L](/src/mta_od_data/bullets/L.svg)) | 22,625 | 24,620 | 11,377 | 11,248 | 0 | 0 | 99,360 | 8:00 AM | 2,144 |
| Cortlandt St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 22,547 | 33,774 | 10,858 | 11,689 | 3,774 | 3,774 | 29,046 | 5:00 PM | 2,542 |
| Prince St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 22,523 | 29,181 | 10,796 | 11,728 | 13 | 6 | 43,550 | 5:00 PM | 2,361 |
| 7 Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 22,501 | 27,610 | 11,131 | 11,369 | 652 | 326 | 61,956 | 8:00 AM | 2,582 |
| 28 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 22,363 | 29,503 | 10,866 | 11,497 | 1 | 0 | 87,059 | 5:00 PM | 2,252 |
| Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 22,264 | 31,288 | 11,446 | 10,817 | 1,198 | 599 | 35,839 | 5:00 PM | 2,270 |
| Spring St (![6](/src/mta_od_data/bullets/6.svg)) | 21,723 | 25,460 | 10,490 | 11,233 | 0 | 0 | 34,638 | 5:00 PM | 2,045 |
| 110 St (![1](/src/mta_od_data/bullets/1.svg)) | 21,718 | 26,395 | 10,929 | 10,789 | 0 | 0 | 130,742 | 5:00 PM | 2,002 |
| 103 St (![6](/src/mta_od_data/bullets/6.svg)) | 21,577 | 28,770 | 10,995 | 10,582 | 106 | 53 | 84,684 | 8:00 AM | 2,339 |
| Steinway St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 21,471 | 32,935 | 10,666 | 10,805 | 31 | 16 | 74,563 | 8:00 AM | 1,985 |
| Broadway (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 21,330 | 22,439 | 10,773 | 10,557 | 0 | 0 | 65,190 | 8:00 AM | 2,260 |
| 137 St-City College (![1](/src/mta_od_data/bullets/1.svg)) | 21,297 | 29,561 | 10,675 | 10,622 | 0 | 0 | 86,538 | 8:00 AM | 1,862 |
| 21 St-Queensbridge (![M](/src/mta_od_data/bullets/M.svg)) | 20,912 | 25,769 | 10,590 | 10,322 | 45 | 22 | 149,664 | 8:00 AM | 1,922 |
| Christopher St-Stonewall (![1](/src/mta_od_data/bullets/1.svg)) | 20,896 | 22,571 | 10,203 | 10,692 | 0 | 0 | 71,926 | 5:00 PM | 1,899 |
| 103 St (![1](/src/mta_od_data/bullets/1.svg)) | 20,755 | 26,198 | 10,432 | 10,322 | 0 | 0 | 145,027 | 8:00 AM | 1,919 |
| 86 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 20,485 | 24,012 | 10,204 | 10,280 | 0 | 0 | 66,395 | 8:00 AM | 2,069 |
| Hunts Point Av (![6](/src/mta_od_data/bullets/6.svg)) | 20,438 | 28,802 | 10,483 | 9,955 | 4,474 | 2,237 | 73,966 | 5:00 PM | 1,872 |
| High St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 20,182 | 25,783 | 9,965 | 10,216 | 4 | 2 | 177,412 | 5:00 PM | 2,137 |
| 8 Av (![N](/src/mta_od_data/bullets/N.svg)) | 20,176 | 25,014 | 10,262 | 9,914 | 0 | 0 | 51,154 | 8:00 AM | 1,672 |
| Greenpoint Av (![G](/src/mta_od_data/bullets/G.svg)) | 20,086 | 22,430 | 9,908 | 10,178 | 0 | 0 | 54,060 | 6:00 PM | 2,073 |
| 135 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 19,995 | 31,455 | 9,992 | 10,003 | 1,183 | 592 | 75,336 | 8:00 AM | 1,998 |
| 86 St (![R](/src/mta_od_data/bullets/R.svg)) | 19,774 | 24,050 | 10,211 | 9,563 | 0 | 0 | 9,192 | 5:00 PM | 1,887 |
| Euclid Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 19,606 | 27,959 | 9,990 | 9,617 | 3,784 | 1,892 | 67,892 | 7:00 AM | 1,957 |
| Church Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 19,370 | 25,643 | 9,912 | 9,458 | 3,550 | 1,775 | 46,734 | 5:00 PM | 2,491 |
| 40 St-Lowery St (![7](/src/mta_od_data/bullets/7.svg)) | 19,310 | 23,638 | 9,591 | 9,719 | 446 | 223 | 190,479 | 8:00 AM | 1,966 |
| 33 St-Rawson St (![7](/src/mta_od_data/bullets/7.svg)) | 19,306 | 24,750 | 9,474 | 9,832 | 20 | 10 | 193,127 | 8:00 AM | 2,014 |
| World Trade Center (![E](/src/mta_od_data/bullets/E.svg)) | 19,137 | 27,944 | 9,806 | 9,331 | 4,796 | 4,796 | 0 | 5:00 PM | 2,124 |
| 72 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 19,136 | 19,940 | 9,444 | 9,692 | 0 | 0 | 95,080 | 5:00 PM | 1,878 |
| Borough Hall (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 18,923 | 28,179 | 10,602 | 8,321 | 4,254 | 4,254 | 76,707 | 8:00 AM | 2,155 |
| Nassau Av (![G](/src/mta_od_data/bullets/G.svg)) | 18,914 | 22,587 | 9,266 | 9,648 | 0 | 0 | 54,914 | 5:00 PM | 2,020 |
| Canal St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 18,641 | 25,792 | 8,467 | 10,175 | 8,013 | 7,978 | 33,955 | 5:00 PM | 1,957 |
| Astoria Blvd (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 18,579 | 5,259 | 9,386 | 9,193 | 0 | 0 | 25,881 | 8:00 AM | 1,977 |
| Church Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 18,221 | 23,717 | 9,248 | 8,973 | 2,724 | 1,362 | 31,101 | 7:00 AM | 1,925 |
| 96 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 17,876 | 23,082 | 8,887 | 8,989 | 0 | 0 | 57,627 | 5:00 PM | 1,847 |
| Jefferson St (![L](/src/mta_od_data/bullets/L.svg)) | 17,707 | 16,707 | 8,719 | 8,988 | 0 | 0 | 114,608 | 6:00 PM | 1,531 |
| 110 St (![6](/src/mta_od_data/bullets/6.svg)) | 17,603 | 22,818 | 9,020 | 8,583 | 5 | 3 | 79,114 | 8:00 AM | 1,819 |
| 175 St (![A](/src/mta_od_data/bullets/A.svg)) | 17,598 | 29,294 | 8,933 | 8,665 | 0 | 0 | 46,681 | 5:00 PM | 1,678 |
| Graham Av (![L](/src/mta_od_data/bullets/L.svg)) | 17,514 | 20,898 | 8,764 | 8,750 | 0 | 0 | 152,007 | 8:00 AM | 1,753 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 17,420 | 23,159 | 8,697 | 8,723 | 0 | 0 | 150,577 | 8:00 AM | 1,830 |
| 125 St (![1](/src/mta_od_data/bullets/1.svg)) | 17,099 | 18,935 | 8,487 | 8,612 | 0 | 0 | 100,373 | 5:00 PM | 1,747 |
| 181 St (![A](/src/mta_od_data/bullets/A.svg)) | 16,758 | 23,822 | 8,364 | 8,394 | 0 | 0 | 31,346 | 8:00 AM | 1,609 |
| Roosevelt Island (![M](/src/mta_od_data/bullets/M.svg)) | 16,704 | 18,056 | 8,383 | 8,321 | 475 | 238 | 161,256 | 5:00 PM | 1,526 |
| 157 St (![1](/src/mta_od_data/bullets/1.svg)) | 16,304 | 25,536 | 8,192 | 8,111 | 0 | 0 | 71,124 | 5:00 PM | 1,386 |
| 116 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 16,203 | 23,831 | 8,165 | 8,038 | 131 | 65 | 93,122 | 5:00 PM | 1,414 |
| 181 St (![1](/src/mta_od_data/bullets/1.svg)) | 15,865 | 22,755 | 8,240 | 7,625 | 0 | 0 | 61,921 | 5:00 PM | 1,321 |
| 53 St (![R](/src/mta_od_data/bullets/R.svg)) | 15,740 | 19,365 | 8,007 | 7,733 | 359 | 180 | 49,869 | 7:00 AM | 1,466 |
| Flushing Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 15,591 | 19,859 | 7,902 | 7,689 | 596 | 298 | 56,798 | 5:00 PM | 1,454 |
| Fordham Rd (![4](/src/mta_od_data/bullets/4.svg)) | 15,518 | 22,159 | 8,013 | 7,505 | 0 | 0 | 41,925 | 3:00 PM | 1,270 |
| Bedford-Nostrand Avs (![G](/src/mta_od_data/bullets/G.svg)) | 15,240 | 19,331 | 7,740 | 7,500 | 0 | 0 | 51,028 | 8:00 AM | 1,492 |
| Halsey St (![L](/src/mta_od_data/bullets/L.svg)) | 14,989 | 16,321 | 7,593 | 7,396 | 0 | 0 | 60,699 | 8:00 AM | 1,335 |
| Livonia Av (![L](/src/mta_od_data/bullets/L.svg)) | 14,768 | 19,666 | 7,277 | 7,491 | 9,155 | 9,155 | 31,686 | 5:00 PM | 1,284 |
| 167 St (![4](/src/mta_od_data/bullets/4.svg)) | 14,761 | 19,268 | 7,558 | 7,204 | 94 | 47 | 91,504 | 8:00 AM | 1,400 |
| 231 St (![1](/src/mta_od_data/bullets/1.svg)) | 14,716 | 21,432 | 7,424 | 7,292 | 0 | 0 | 17,545 | 7:00 AM | 1,468 |
| Burnside Av (![4](/src/mta_od_data/bullets/4.svg)) | 14,586 | 22,025 | 7,620 | 6,966 | 531 | 265 | 61,562 | 7:00 AM | 1,260 |
| 45 St (![R](/src/mta_od_data/bullets/R.svg)) | 14,544 | 17,440 | 7,465 | 7,079 | 105 | 53 | 59,763 | 7:00 AM | 1,336 |
| Franklin Av (![C](/src/mta_od_data/bullets/C.svg)) | 14,484 | 20,066 | 7,079 | 7,405 | 7,261 | 7,261 | 47,239 | 5:00 PM | 1,309 |
| Fordham Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 14,413 | 26,441 | 7,348 | 7,065 | 534 | 267 | 28,731 | 5:00 PM | 1,390 |
| Inwood-207 St (![A](/src/mta_od_data/bullets/A.svg)) | 14,351 | 21,146 | 7,299 | 7,052 | 0 | 0 | 0 | 8:00 AM | 1,319 |
| 3 Av-138 St (![6](/src/mta_od_data/bullets/6.svg)) | 14,258 | 19,258 | 7,280 | 6,978 | 274 | 137 | 103,371 | 8:00 AM | 1,513 |
| 145 St (![1](/src/mta_od_data/bullets/1.svg)) | 14,226 | 19,452 | 7,139 | 7,087 | 0 | 0 | 79,742 | 4:00 PM | 1,163 |
| Kingsbridge Rd (![4](/src/mta_od_data/bullets/4.svg)) | 14,133 | 19,666 | 7,289 | 6,844 | 0 | 0 | 29,800 | 7:00 AM | 1,423 |
| Court St (![R](/src/mta_od_data/bullets/R.svg)) | 14,089 | 20,610 | 6,336 | 7,752 | 5,051 | 5,051 | 33,130 | 5:00 PM | 1,453 |
| Union St (![R](/src/mta_od_data/bullets/R.svg)) | 14,079 | 16,107 | 7,123 | 6,956 | 4 | 2 | 81,253 | 8:00 AM | 1,420 |
| Tremont Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 14,067 | 22,983 | 7,229 | 6,838 | 1,745 | 872 | 47,066 | 5:00 PM | 1,611 |
| Morgan Av (![L](/src/mta_od_data/bullets/L.svg)) | 13,965 | 15,524 | 6,857 | 7,107 | 0 | 0 | 126,928 | 5:00 PM | 1,253 |
| Clinton-Washington Avs (![C](/src/mta_od_data/bullets/C.svg)) | 13,945 | 16,337 | 7,022 | 6,923 | 0 | 0 | 51,348 | 8:00 AM | 1,601 |
| 67 Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 13,876 | 19,560 | 7,104 | 6,771 | 0 | 0 | 27,970 | 8:00 AM | 1,496 |
| 46 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 13,870 | 19,042 | 6,942 | 6,928 | 17 | 9 | 71,325 | 8:00 AM | 1,365 |
| Winthrop St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 13,748 | 14,623 | 6,977 | 6,772 | 0 | 0 | 62,762 | 8:00 AM | 1,473 |
| 110 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 13,572 | 16,649 | 6,832 | 6,739 | 0 | 0 | 47,304 | 5:00 PM | 1,248 |
| Chambers St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 13,449 | 18,945 | 5,482 | 7,967 | 6,896 | 6,896 | 26,400 | 8:00 AM | 1,381 |
| Bay Ridge Av (![R](/src/mta_od_data/bullets/R.svg)) | 13,316 | 16,597 | 6,800 | 6,517 | 0 | 0 | 37,137 | 7:00 AM | 1,307 |
| Grand Army Plaza (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 13,270 | 17,399 | 6,543 | 6,727 | 125 | 63 | 69,427 | 8:00 AM | 1,461 |
| 18 St (![1](/src/mta_od_data/bullets/1.svg)) | 13,250 | 19,635 | 6,470 | 6,780 | 0 | 0 | 84,727 | 5:00 PM | 1,324 |
| Rector St (![1](/src/mta_od_data/bullets/1.svg)) | 13,207 | 19,213 | 6,611 | 6,596 | 0 | 0 | 25,379 | 8:00 AM | 1,385 |
| 3 Av (![L](/src/mta_od_data/bullets/L.svg)) | 12,984 | 13,481 | 6,220 | 6,764 | 0 | 0 | 226,642 | 6:00 PM | 1,241 |
| Hoyt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 12,965 | 16,757 | 6,361 | 6,604 | 0 | 0 | 77,622 | 5:00 PM | 1,282 |
| Junius St (![3](/src/mta_od_data/bullets/3.svg)) | 12,961 | 16,992 | 6,492 | 6,468 | 9,155 | 9,155 | 14,812 | 7:00 AM | 1,148 |
| 169 St (![F](/src/mta_od_data/bullets/F.svg)) | 12,890 | 17,173 | 6,610 | 6,280 | 0 | 0 | 28,378 | 5:00 PM | 1,128 |
| Rockaway Blvd (![A](/src/mta_od_data/bullets/A.svg)) | 12,695 | 17,557 | 6,332 | 6,363 | 791 | 395 | 42,511 | 7:00 AM | 1,202 |
| Northern Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 12,673 | 15,539 | 6,382 | 6,291 | 7 | 4 | 66,247 | 8:00 AM | 1,226 |
| Bay Pkwy (![D](/src/mta_od_data/bullets/D.svg)) | 12,404 | 17,040 | 6,251 | 6,154 | 16 | 8 | 14,044 | 7:00 AM | 1,145 |
| Montrose Av (![L](/src/mta_od_data/bullets/L.svg)) | 12,372 | 14,637 | 6,120 | 6,253 | 0 | 0 | 136,638 | 8:00 AM | 1,142 |
| Parsons Blvd (![F](/src/mta_od_data/bullets/F.svg)) | 12,348 | 15,303 | 6,380 | 5,968 | 780 | 390 | 41,800 | 7:00 AM | 1,300 |
| 167 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 12,340 | 18,862 | 6,210 | 6,129 | 0 | 0 | 54,553 | 7:00 AM | 1,037 |
| Simpson St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 12,299 | 17,619 | 6,241 | 6,058 | 0 | 0 | 75,791 | 7:00 AM | 1,128 |
| 110 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 12,264 | 18,842 | 6,059 | 6,205 | 42 | 21 | 101,939 | 8:00 AM | 1,214 |
| Gates Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 12,199 | 16,243 | 6,246 | 5,953 | 56 | 28 | 34,604 | 8:00 AM | 1,140 |
| Grand St (![L](/src/mta_od_data/bullets/L.svg)) | 12,147 | 14,399 | 5,982 | 6,165 | 0 | 0 | 144,569 | 8:00 AM | 1,076 |
| 191 St (![1](/src/mta_od_data/bullets/1.svg)) | 12,124 | 16,195 | 6,212 | 5,912 | 0 | 0 | 55,444 | 7:00 AM | 1,228 |
| 170 St (![4](/src/mta_od_data/bullets/4.svg)) | 12,086 | 17,695 | 6,144 | 5,942 | 0 | 0 | 83,378 | 7:00 AM | 1,204 |
| Kingston-Throop Avs (![C](/src/mta_od_data/bullets/C.svg)) | 11,998 | 15,211 | 6,081 | 5,917 | 0 | 0 | 36,623 | 8:00 AM | 1,149 |
| 36 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 11,978 | 15,028 | 5,994 | 5,985 | 0 | 0 | 84,429 | 8:00 AM | 1,158 |
| Newkirk Av-Little Haiti (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 11,971 | 15,670 | 6,207 | 5,765 | 0 | 0 | 30,831 | 7:00 AM | 1,188 |
| Fulton St (![G](/src/mta_od_data/bullets/G.svg)) | 11,950 | 12,505 | 5,754 | 6,195 | 0 | 0 | 53,561 | 8:00 AM | 1,094 |
| Briarwood (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | 11,878 | 15,093 | 6,042 | 5,836 | 3,094 | 1,547 | 75,210 | 6:00 PM | 1,114 |
| Bay Pkwy (![N](/src/mta_od_data/bullets/N.svg)) | 11,640 | 14,277 | 5,914 | 5,727 | 0 | 0 | 24,763 | 7:00 AM | 1,094 |
| Mosholu Pkwy (![4](/src/mta_od_data/bullets/4.svg)) | 11,614 | 18,516 | 5,792 | 5,822 | 0 | 0 | 10,720 | 7:00 AM | 1,148 |
| Avenue U (![Q](/src/mta_od_data/bullets/Q.svg)) | 11,531 | 15,682 | 5,942 | 5,589 | 0 | 0 | 32,689 | 8:00 AM | 1,147 |
| Fort Hamilton Pkwy (![N](/src/mta_od_data/bullets/N.svg)) | 11,528 | 9,687 | 5,874 | 5,654 | 0 | 0 | 48,869 | 7:00 AM | 1,156 |
| Clark St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 11,282 | 12,317 | 5,544 | 5,738 | 0 | 0 | 85,337 | 5:00 PM | 1,078 |
| Pelham Pkwy (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 11,242 | 18,207 | 5,672 | 5,570 | 0 | 0 | 37,772 | 7:00 AM | 968 |
| Broad St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 11,138 | 17,748 | 5,376 | 5,762 | 0 | 0 | 0 | 5:00 PM | 1,333 |
| Franklin St (![1](/src/mta_od_data/bullets/1.svg)) | 11,051 | 12,086 | 5,388 | 5,663 | 5 | 2 | 45,153 | 5:00 PM | 1,193 |
| Dyckman St (![A](/src/mta_od_data/bullets/A.svg)) | 11,029 | 15,473 | 5,574 | 5,455 | 4 | 2 | 14,337 | 8:00 AM | 947 |
| 116 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 10,992 | 15,841 | 5,574 | 5,418 | 21 | 10 | 43,361 | 5:00 PM | 999 |
| Clinton-Washington Avs (![G](/src/mta_od_data/bullets/G.svg)) | 10,989 | 12,233 | 5,461 | 5,528 | 0 | 0 | 53,478 | 8:00 AM | 1,201 |
| 135 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 10,853 | 14,575 | 5,535 | 5,318 | 834 | 417 | 44,044 | 5:00 PM | 1,036 |
| Woodlawn (![4](/src/mta_od_data/bullets/4.svg)) | 10,850 | 15,159 | 5,541 | 5,309 | 0 | 0 | 0 | 7:00 AM | 1,035 |
| 79 St (![D](/src/mta_od_data/bullets/D.svg)) | 10,845 | 13,623 | 5,497 | 5,347 | 0 | 0 | 38,505 | 7:00 AM | 1,186 |
| Dyckman St (![1](/src/mta_od_data/bullets/1.svg)) | 10,841 | 13,565 | 5,705 | 5,136 | 0 | 0 | 48,356 | 4:00 PM | 992 |
| Halsey St (![J](/src/mta_od_data/bullets/J.svg)) | 10,749 | 14,663 | 5,516 | 5,233 | 80 | 40 | 31,253 | 8:00 AM | 1,030 |
| Ozone Park-Lefferts Blvd (![A](/src/mta_od_data/bullets/A.svg)) | 10,683 | 16,397 | 5,473 | 5,210 | 0 | 0 | 0 | 7:00 AM | 1,106 |
| Cortelyou Rd (![Q](/src/mta_od_data/bullets/Q.svg)) | 10,616 | 13,800 | 5,388 | 5,229 | 0 | 0 | 51,365 | 8:00 AM | 1,052 |
| 15 St-Prospect Park (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 10,584 | 14,162 | 5,262 | 5,322 | 5 | 3 | 52,983 | 8:00 AM | 1,134 |
| Prospect Av (![R](/src/mta_od_data/bullets/R.svg)) | 10,574 | 13,152 | 5,351 | 5,222 | 43 | 22 | 77,311 | 8:00 AM | 1,116 |
| Fort Hamilton Pkwy (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 10,540 | 13,341 | 5,274 | 5,266 | 0 | 0 | 43,822 | 8:00 AM | 1,175 |
| Bedford Park Blvd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 10,497 | 16,151 | 5,349 | 5,148 | 519 | 260 | 9,608 | 7:00 AM | 1,157 |
| Avenue M (![Q](/src/mta_od_data/bullets/Q.svg)) | 10,496 | 12,930 | 5,295 | 5,201 | 0 | 0 | 36,418 | 8:00 AM | 1,242 |
| Elder Av (![6](/src/mta_od_data/bullets/6.svg)) | 10,481 | 14,504 | 5,312 | 5,170 | 0 | 0 | 37,269 | 7:00 AM | 1,016 |
| 174 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 10,464 | 15,133 | 5,405 | 5,059 | 250 | 125 | 65,411 | 7:00 AM | 1,026 |
| Parkside Av (![Q](/src/mta_od_data/bullets/Q.svg)) | 10,373 | 11,894 | 5,242 | 5,130 | 0 | 0 | 73,979 | 5:00 PM | 980 |
| Fresh Pond Rd (![M](/src/mta_od_data/bullets/M.svg)) | 10,323 | 12,974 | 5,227 | 5,096 | 0 | 0 | 6,503 | 7:00 AM | 1,005 |
| New Utrecht Av (![N](/src/mta_od_data/bullets/N.svg)) | 10,280 | 12,096 | 4,977 | 5,303 | 5,214 | 5,214 | 44,008 | 7:00 AM | 991 |
| Prospect Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 10,229 | 15,403 | 5,229 | 5,001 | 0 | 0 | 86,738 | 7:00 AM | 979 |
| 18 Av (![D](/src/mta_od_data/bullets/D.svg)) | 10,170 | 13,416 | 5,130 | 5,040 | 0 | 0 | 30,769 | 7:00 AM | 1,049 |
| Kosciuszko St (![J](/src/mta_od_data/bullets/J.svg)) | 10,093 | 12,307 | 5,177 | 4,915 | 43 | 21 | 40,339 | 8:00 AM | 905 |
| Morrison Av-Soundview (![6](/src/mta_od_data/bullets/6.svg)) | 10,092 | 14,366 | 5,119 | 4,973 | 0 | 0 | 29,551 | 7:00 AM | 1,129 |
| 9 Av (![D](/src/mta_od_data/bullets/D.svg)) | 10,073 | 12,007 | 5,081 | 4,991 | 62 | 31 | 57,628 | 8:00 AM | 939 |
| Norwood-205 St (![D](/src/mta_od_data/bullets/D.svg)) | 10,003 | 18,432 | 4,988 | 5,014 | 0 | 0 | 0 | 7:00 AM | 991 |
| Canal St (![1](/src/mta_od_data/bullets/1.svg)) | 9,967 | 16,131 | 4,829 | 5,138 | 19 | 10 | 51,264 | 5:00 PM | 1,177 |
| Kings Hwy (![N](/src/mta_od_data/bullets/N.svg)) | 9,866 | 9,457 | 5,039 | 4,827 | 49 | 25 | 17,391 | 7:00 AM | 1,033 |
| 207 St (![1](/src/mta_od_data/bullets/1.svg)) | 9,842 | 13,178 | 4,972 | 4,869 | 0 | 0 | 41,235 | 7:00 AM | 827 |
| Kingsbridge Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 9,829 | 17,344 | 5,007 | 4,822 | 0 | 0 | 19,493 | 7:00 AM | 1,020 |
| Sutter Av-Rutland Rd (![3](/src/mta_od_data/bullets/3.svg)) | 9,791 | 13,844 | 5,308 | 4,483 | 37 | 18 | 32,112 | 7:00 AM | 1,025 |
| Avenue J (![Q](/src/mta_od_data/bullets/Q.svg)) | 9,728 | 13,191 | 4,917 | 4,811 | 0 | 0 | 41,019 | 8:00 AM | 1,022 |
| Lafayette Av (![C](/src/mta_od_data/bullets/C.svg)) | 9,727 | 11,336 | 4,796 | 4,931 | 0 | 0 | 58,742 | 5:00 PM | 915 |
| Castle Hill Av (![6](/src/mta_od_data/bullets/6.svg)) | 9,703 | 14,172 | 4,938 | 4,765 | 0 | 0 | 27,466 | 7:00 AM | 1,041 |
| Classon Av (![G](/src/mta_od_data/bullets/G.svg)) | 9,638 | 12,025 | 4,911 | 4,727 | 0 | 0 | 53,239 | 8:00 AM | 1,057 |
| West Farms Sq-E Tremont Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 9,528 | 15,520 | 4,892 | 4,636 | 364 | 182 | 60,276 | 4:00 PM | 881 |
| Pelham Bay Park (![6](/src/mta_od_data/bullets/6.svg)) | 9,504 | 15,295 | 4,954 | 4,551 | 0 | 0 | 0 | 7:00 AM | 1,008 |
| Sterling St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 9,467 | 11,992 | 4,841 | 4,627 | 0 | 0 | 75,030 | 8:00 AM | 948 |
| Franklin Av (![S](/src/mta_od_data/bullets/S.svg)) | 9,466 | 12,753 | 4,945 | 4,521 | 7,261 | 7,261 | 0 | 5:00 PM | 832 |
| 77 St (![R](/src/mta_od_data/bullets/R.svg)) | 9,277 | 12,014 | 4,772 | 4,505 | 0 | 0 | 28,865 | 7:00 AM | 952 |
| Bay Ridge-95 St (![R](/src/mta_od_data/bullets/R.svg)) | 9,201 | 12,570 | 4,752 | 4,449 | 0 | 0 | 0 | 7:00 AM | 920 |
| Gun Hill Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 9,184 | 15,059 | 4,765 | 4,419 | 53 | 26 | 22,994 | 7:00 AM | 871 |
| City Hall (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 9,134 | 13,374 | 4,544 | 4,590 | 0 | 0 | 36,907 | 5:00 PM | 989 |
| Myrtle-Willoughby Avs (![G](/src/mta_od_data/bullets/G.svg)) | 9,118 | 12,963 | 4,618 | 4,500 | 0 | 0 | 55,669 | 8:00 AM | 888 |
| Van Cortlandt Park-242 St (![1](/src/mta_od_data/bullets/1.svg)) | 9,006 | 14,324 | 4,678 | 4,328 | 0 | 0 | 0 | 7:00 AM | 1,065 |
| 138 St-Grand Concourse (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 8,961 | 10,307 | 4,527 | 4,435 | 2,029 | 1,015 | 159,873 | 3:00 PM | 782 |
| 238 St (![1](/src/mta_od_data/bullets/1.svg)) | 8,911 | 10,540 | 4,430 | 4,481 | 94 | 47 | 8,940 | 5:00 PM | 826 |
| Ralph Av (![C](/src/mta_od_data/bullets/C.svg)) | 8,860 | 12,727 | 4,531 | 4,329 | 0 | 0 | 27,986 | 8:00 AM | 765 |
| Bedford Park Blvd (![4](/src/mta_od_data/bullets/4.svg)) | 8,851 | 11,706 | 4,505 | 4,346 | 0 | 0 | 22,003 | 3:00 PM | 952 |
| 176 St (![4](/src/mta_od_data/bullets/4.svg)) | 8,841 | 11,981 | 4,589 | 4,252 | 0 | 0 | 72,722 | 7:00 AM | 883 |
| Rector St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 8,819 | 14,481 | 4,491 | 4,327 | 0 | 0 | 34,897 | 8:00 AM | 935 |
| 62 St (![D](/src/mta_od_data/bullets/D.svg)) | 8,776 | 10,509 | 4,546 | 4,231 | 5,214 | 5,214 | 48,905 | 7:00 AM | 825 |
| Jackson Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 8,757 | 11,690 | 4,454 | 4,304 | 0 | 0 | 93,600 | 8:00 AM | 880 |
| Rockaway Av (![C](/src/mta_od_data/bullets/C.svg)) | 8,719 | 11,977 | 4,431 | 4,288 | 0 | 0 | 23,195 | 8:00 AM | 772 |
| 18 Av (![N](/src/mta_od_data/bullets/N.svg)) | 8,661 | 7,962 | 4,377 | 4,284 | 0 | 0 | 39,552 | 7:00 AM | 813 |
| 183 St (![4](/src/mta_od_data/bullets/4.svg)) | 8,654 | 12,597 | 4,451 | 4,203 | 0 | 0 | 55,520 | 7:00 AM | 791 |
| 170 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 8,593 | 14,791 | 4,397 | 4,196 | 0 | 0 | 48,481 | 7:00 AM | 805 |
| Grant Av (![A](/src/mta_od_data/bullets/A.svg)) | 8,548 | 12,610 | 4,374 | 4,174 | 154 | 77 | 62,499 | 7:00 AM | 837 |
| Broadway (![G](/src/mta_od_data/bullets/G.svg)) | 8,540 | 10,327 | 4,289 | 4,251 | 0 | 0 | 59,083 | 8:00 AM | 867 |
| 71 St (![D](/src/mta_od_data/bullets/D.svg)) | 8,415 | 12,266 | 4,247 | 4,167 | 0 | 0 | 46,608 | 7:00 AM | 859 |
| Woodhaven Blvd (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 8,388 | 10,027 | 4,243 | 4,145 | 120 | 60 | 36,465 | 7:00 AM | 825 |
| Hunters Point Av (![7](/src/mta_od_data/bullets/7.svg)) | 8,387 | 14,861 | 4,174 | 4,213 | 0 | 0 | 163,626 | 8:00 AM | 1,006 |
| 20 Av (![D](/src/mta_od_data/bullets/D.svg)) | 8,378 | 10,867 | 4,225 | 4,154 | 0 | 0 | 24,173 | 7:00 AM | 783 |
| Jamaica-Van Wyck (![E](/src/mta_od_data/bullets/E.svg)) | 8,366 | 10,011 | 4,240 | 4,126 | 44 | 22 | 83,450 | 7:00 AM | 862 |
| Smith-9 Sts (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 8,281 | 10,796 | 4,148 | 4,133 | 97 | 48 | 91,086 | 5:00 PM | 760 |
| Lorimer St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 8,273 | 12,662 | 4,111 | 4,161 | 240 | 120 | 61,799 | 8:00 AM | 786 |
| Wilson Av (![L](/src/mta_od_data/bullets/L.svg)) | 8,198 | 9,678 | 4,074 | 4,125 | 0 | 0 | 57,858 | 8:00 AM | 699 |
| New Lots Av (![3](/src/mta_od_data/bullets/3.svg)) | 8,149 | 11,147 | 4,386 | 3,763 | 169 | 85 | 0 | 7:00 AM | 868 |
| 36 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 8,080 | 12,414 | 3,983 | 4,096 | 1,034 | 517 | 86,017 | 8:00 AM | 715 |
| 103 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 8,049 | 10,552 | 4,024 | 4,025 | 2 | 1 | 55,953 | 8:00 AM | 796 |
| Far Rockaway-Mott Av (![A](/src/mta_od_data/bullets/A.svg)) | 7,951 | 13,733 | 4,339 | 3,612 | 0 | 0 | 0 | 7:00 AM | 742 |
| Saratoga Av (![3](/src/mta_od_data/bullets/3.svg)) | 7,949 | 11,019 | 4,209 | 3,740 | 213 | 107 | 26,810 | 7:00 AM | 894 |
| Forest Av (![M](/src/mta_od_data/bullets/M.svg)) | 7,914 | 9,322 | 4,036 | 3,879 | 0 | 0 | 16,204 | 5:00 PM | 734 |
| Botanic Garden (![S](/src/mta_od_data/bullets/S.svg)) | 7,904 | 10,508 | 4,063 | 3,841 | 5,321 | 5,321 | 5,457 | 8:00 AM | 711 |
| W 8 St-NY Aquarium (![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 7,901 | 9,973 | 3,924 | 3,977 | 3,263 | 1,631 | 24,319 | 5:00 PM | 701 |
| Brook Av (![6](/src/mta_od_data/bullets/6.svg)) | 7,856 | 12,283 | 4,083 | 3,772 | 0 | 0 | 64,745 | 7:00 AM | 812 |
| Marble Hill-225 St (![1](/src/mta_od_data/bullets/1.svg)) | 7,839 | 11,120 | 3,939 | 3,900 | 0 | 0 | 31,694 | 7:00 AM | 743 |
| 20 Av (![N](/src/mta_od_data/bullets/N.svg)) | 7,752 | 8,126 | 3,987 | 3,766 | 0 | 0 | 34,017 | 7:00 AM | 955 |
| Eastern Pkwy (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 7,751 | 8,824 | 3,771 | 3,980 | 352 | 176 | 66,165 | 8:00 AM | 765 |
| Bergen St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 7,724 | 8,415 | 3,848 | 3,876 | 18 | 9 | 78,372 | 8:00 AM | 873 |
| Westchester Sq-E Tremont Av (![6](/src/mta_od_data/bullets/6.svg)) | 7,686 | 13,583 | 3,896 | 3,789 | 0 | 0 | 17,723 | 7:00 AM | 748 |
| Beverly Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 7,563 | 9,097 | 3,914 | 3,649 | 0 | 0 | 42,114 | 7:00 AM | 753 |
| Fort Hamilton Pkwy (![D](/src/mta_od_data/bullets/D.svg)) | 7,548 | 8,768 | 3,792 | 3,756 | 0 | 0 | 53,505 | 8:00 AM | 764 |
| Neck Rd (![Q](/src/mta_od_data/bullets/Q.svg)) | 7,539 | 9,453 | 3,931 | 3,608 | 0 | 0 | 28,254 | 8:00 AM | 809 |
| Rockaway Av (![3](/src/mta_od_data/bullets/3.svg)) | 7,506 | 10,293 | 4,068 | 3,438 | 705 | 353 | 22,405 | 7:00 AM | 883 |
| Knickerbocker Av (![M](/src/mta_od_data/bullets/M.svg)) | 7,474 | 9,932 | 3,908 | 3,566 | 0 | 0 | 24,484 | 8:00 AM | 710 |
| 190 St (![A](/src/mta_od_data/bullets/A.svg)) | 7,361 | 10,913 | 3,646 | 3,715 | 0 | 0 | 25,020 | 8:00 AM | 719 |
| Howard Beach-JFK (![A](/src/mta_od_data/bullets/A.svg)) | 7,359 | 7,458 | 4,293 | 3,066 | 874 | 437 | 19,003 | 5:00 PM | 631 |
| Bowery (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 7,323 | 9,485 | 3,491 | 3,831 | 0 | 0 | 46,731 | 5:00 PM | 651 |
| Mt Eden Av (![4](/src/mta_od_data/bullets/4.svg)) | 7,304 | 10,751 | 3,792 | 3,512 | 0 | 0 | 79,287 | 7:00 AM | 754 |
| E 149 St (![6](/src/mta_od_data/bullets/6.svg)) | 7,225 | 9,996 | 3,742 | 3,482 | 0 | 0 | 54,931 | 7:00 AM | 746 |
| 80 St (![A](/src/mta_od_data/bullets/A.svg)) | 7,212 | 9,894 | 3,627 | 3,584 | 179 | 90 | 56,889 | 7:00 AM | 643 |
| Sutphin Blvd (![F](/src/mta_od_data/bullets/F.svg)) | 7,138 | 9,209 | 3,672 | 3,466 | 0 | 0 | 50,244 | 7:00 AM | 603 |
| 39 Av-Dutch Kills (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 7,095 | 5,712 | 3,577 | 3,517 | 0 | 0 | 94,551 | 8:00 AM | 716 |
| Freeman St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 7,002 | 9,550 | 3,554 | 3,447 | 0 | 0 | 72,586 | 7:00 AM | 707 |
| 25 Av (![D](/src/mta_od_data/bullets/D.svg)) | 6,932 | 10,723 | 3,506 | 3,427 | 0 | 0 | 9,224 | 7:00 AM | 769 |
| Middle Village-Metropolitan Av (![M](/src/mta_od_data/bullets/M.svg)) | 6,899 | 8,026 | 3,554 | 3,345 | 0 | 0 | 0 | 7:00 AM | 768 |
| Crescent St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 6,882 | 9,548 | 3,420 | 3,462 | 43 | 22 | 42,348 | 7:00 AM | 599 |
| Broad Channel (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 6,870 | 13,589 | 3,436 | 3,434 | 6,385 | 3,192 | 16,341 | 4:00 PM | 546 |
| 182-183 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 6,848 | 10,243 | 3,553 | 3,296 | 0 | 0 | 30,843 | 7:00 AM | 692 |
| 174-175 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 6,803 | 10,589 | 3,522 | 3,281 | 0 | 0 | 43,749 | 7:00 AM | 604 |
| 163 St-Amsterdam Av (![C](/src/mta_od_data/bullets/C.svg)) | 6,776 | 9,603 | 3,396 | 3,380 | 0 | 0 | 14,704 | 7:00 AM | 561 |
| St Lawrence Av (![6](/src/mta_od_data/bullets/6.svg)) | 6,750 | 8,928 | 3,458 | 3,292 | 0 | 0 | 25,148 | 7:00 AM | 688 |
| New Lots Av (![L](/src/mta_od_data/bullets/L.svg)) | 6,748 | 10,413 | 3,374 | 3,374 | 744 | 372 | 28,658 | 5:00 PM | 619 |
| Central Av (![M](/src/mta_od_data/bullets/M.svg)) | 6,742 | 9,594 | 3,486 | 3,256 | 0 | 0 | 27,792 | 8:00 AM | 663 |
| Gun Hill Rd (![5](/src/mta_od_data/bullets/5.svg)) | 6,740 | 9,564 | 3,369 | 3,371 | 0 | 0 | 11,046 | 7:00 AM | 696 |
| Eastchester-Dyre Av (![5](/src/mta_od_data/bullets/5.svg)) | 6,694 | 10,694 | 3,443 | 3,251 | 0 | 0 | 0 | 7:00 AM | 674 |
| Avenue U (![N](/src/mta_od_data/bullets/N.svg)) | 6,681 | 7,002 | 3,366 | 3,315 | 0 | 0 | 12,315 | 7:00 AM | 709 |
| 25 St (![R](/src/mta_od_data/bullets/R.svg)) | 6,664 | 8,337 | 3,355 | 3,310 | 99 | 49 | 74,268 | 8:00 AM | 642 |
| Beverley Rd (![Q](/src/mta_od_data/bullets/Q.svg)) | 6,650 | 7,070 | 3,376 | 3,274 | 0 | 0 | 59,173 | 8:00 AM | 630 |
| President St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 6,639 | 8,662 | 3,261 | 3,379 | 2 | 1 | 82,718 | 8:00 AM | 626 |
| Kingston Av (![3](/src/mta_od_data/bullets/3.svg)) | 6,600 | 9,234 | 3,588 | 3,011 | 0 | 0 | 36,062 | 8:00 AM | 655 |
| Ditmas Av (![F](/src/mta_od_data/bullets/F.svg)) | 6,526 | 8,712 | 3,334 | 3,192 | 0 | 0 | 28,950 | 8:00 AM | 691 |
| 52 St (![7](/src/mta_od_data/bullets/7.svg)) | 6,451 | 9,437 | 3,279 | 3,172 | 0 | 0 | 92,119 | 8:00 AM | 637 |
| Allerton Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 6,417 | 11,184 | 3,241 | 3,176 | 0 | 0 | 33,997 | 7:00 AM | 650 |
| Pennsylvania Av (![3](/src/mta_od_data/bullets/3.svg)) | 6,415 | 10,196 | 3,370 | 3,045 | 521 | 260 | 12,009 | 7:00 AM | 694 |
| Wakefield-241 St (![2](/src/mta_od_data/bullets/2.svg)) | 6,356 | 9,431 | 3,314 | 3,042 | 0 | 0 | 0 | 7:00 AM | 652 |
| 75 St-Elderts Ln (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 6,333 | 7,528 | 3,191 | 3,142 | 31 | 15 | 36,769 | 7:00 AM | 702 |
| 65 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | 6,307 | 7,827 | 3,198 | 3,109 | 10 | 5 | 66,633 | 7:00 AM | 549 |
| Avenue H (![Q](/src/mta_od_data/bullets/Q.svg)) | 5,969 | 7,783 | 3,010 | 2,959 | 0 | 0 | 46,305 | 8:00 AM | 595 |
| 18 Av (![F](/src/mta_od_data/bullets/F.svg)) | 5,931 | 8,126 | 2,980 | 2,952 | 0 | 0 | 25,657 | 7:00 AM | 643 |
| Buhre Av (![6](/src/mta_od_data/bullets/6.svg)) | 5,914 | 8,399 | 3,002 | 2,912 | 0 | 0 | 9,360 | 7:00 AM | 718 |
| 50 St (![D](/src/mta_od_data/bullets/D.svg)) | 5,835 | 7,066 | 2,963 | 2,872 | 0 | 0 | 51,815 | 8:00 AM | 619 |
| 85 St-Forest Pkwy (![J](/src/mta_od_data/bullets/J.svg)) | 5,800 | 10,719 | 2,918 | 2,883 | 38 | 19 | 35,796 | 7:00 AM | 618 |
| Flushing Av (![G](/src/mta_od_data/bullets/G.svg)) | 5,746 | 5,473 | 2,882 | 2,864 | 0 | 0 | 58,592 | 8:00 AM | 531 |
| 233 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 5,713 | 10,199 | 2,903 | 2,810 | 0 | 0 | 10,472 | 7:00 AM | 516 |
| 75 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | 5,659 | 7,876 | 2,810 | 2,848 | 54 | 27 | 98,268 | 8:00 AM | 586 |
| Nostrand Av (![3](/src/mta_od_data/bullets/3.svg)) | 5,363 | 8,512 | 2,865 | 2,497 | 0 | 0 | 40,304 | 5:00 PM | 526 |
| 69 St (![7](/src/mta_od_data/bullets/7.svg)) | 5,302 | 6,902 | 2,670 | 2,632 | 0 | 0 | 86,634 | 5:00 PM | 461 |
| Van Siclen Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 5,232 | 5,963 | 2,712 | 2,520 | 5 | 3 | 47,244 | 7:00 AM | 570 |
| Pelham Pkwy (![5](/src/mta_od_data/bullets/5.svg)) | 5,195 | 7,414 | 2,687 | 2,508 | 0 | 0 | 17,248 | 7:00 AM | 653 |
| Sutter Av (![L](/src/mta_od_data/bullets/L.svg)) | 5,170 | 8,070 | 2,566 | 2,604 | 613 | 307 | 41,992 | 7:00 AM | 477 |
| Intervale Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 5,113 | 6,865 | 2,640 | 2,473 | 0 | 0 | 84,426 | 7:00 AM | 489 |
| Ocean Pkwy (![Q](/src/mta_od_data/bullets/Q.svg)) | 5,108 | 7,115 | 2,615 | 2,493 | 0 | 0 | 21,897 | 7:00 AM | 479 |
| Bay 50 St (![D](/src/mta_od_data/bullets/D.svg)) | 5,023 | 6,096 | 2,546 | 2,478 | 0 | 0 | 5,915 | 7:00 AM | 616 |
| Seneca Av (![M](/src/mta_od_data/bullets/M.svg)) | 5,014 | 6,943 | 2,588 | 2,426 | 0 | 0 | 23,638 | 7:00 AM | 463 |
| Van Siclen Av (![C](/src/mta_od_data/bullets/C.svg)) | 5,005 | 6,508 | 2,563 | 2,442 | 6 | 3 | 11,958 | 7:00 AM | 516 |
| Chauncey St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 4,994 | 7,220 | 2,515 | 2,479 | 28 | 14 | 32,686 | 8:00 AM | 441 |
| 88 St (![A](/src/mta_od_data/bullets/A.svg)) | 4,987 | 6,870 | 2,510 | 2,477 | 192 | 96 | 53,113 | 7:00 AM | 536 |
| Longwood Av (![6](/src/mta_od_data/bullets/6.svg)) | 4,902 | 6,748 | 2,488 | 2,414 | 0 | 0 | 52,313 | 7:00 AM | 535 |
| 145 St (![3](/src/mta_od_data/bullets/3.svg)) | 4,804 | 6,760 | 2,474 | 2,329 | 0 | 0 | 4,769 | 7:00 AM | 527 |
| 104 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 4,797 | 6,126 | 2,428 | 2,369 | 2 | 1 | 35,908 | 7:00 AM | 487 |
| Kings Hwy (![F](/src/mta_od_data/bullets/F.svg)) | 4,797 | 7,479 | 2,413 | 2,384 | 0 | 0 | 14,527 | 8:00 AM | 531 |
| East 105 St (![L](/src/mta_od_data/bullets/L.svg)) | 4,786 | 7,776 | 2,427 | 2,358 | 104 | 52 | 24,456 | 7:00 AM | 509 |
| Harlem-148 St (![3](/src/mta_od_data/bullets/3.svg)) | 4,769 | 7,724 | 2,487 | 2,282 | 0 | 0 | 0 | 7:00 AM | 482 |
| Atlantic Av (![L](/src/mta_od_data/bullets/L.svg)) | 4,645 | 3,757 | 2,403 | 2,242 | 246 | 123 | 44,833 | 7:00 AM | 539 |
| Hewes St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | 4,644 | 7,240 | 2,350 | 2,294 | 57 | 29 | 65,576 | 8:00 AM | 419 |
| Baychester Av (![5](/src/mta_od_data/bullets/5.svg)) | 4,576 | 8,754 | 2,331 | 2,245 | 5 | 2 | 6,650 | 7:00 AM | 601 |
| Cypress Av (![6](/src/mta_od_data/bullets/6.svg)) | 4,573 | 7,367 | 2,356 | 2,217 | 0 | 0 | 62,325 | 7:00 AM | 488 |
| Morris Park (![5](/src/mta_od_data/bullets/5.svg)) | 4,451 | 5,581 | 2,301 | 2,149 | 0 | 0 | 21,879 | 7:00 AM | 551 |
| Norwood Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 4,449 | 7,219 | 2,202 | 2,246 | 110 | 55 | 43,179 | 7:00 AM | 485 |
| 225 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 4,448 | 8,128 | 2,288 | 2,159 | 0 | 0 | 15,944 | 7:00 AM | 460 |
| Avenue N (![F](/src/mta_od_data/bullets/F.svg)) | 4,421 | 6,447 | 2,252 | 2,169 | 0 | 0 | 20,847 | 8:00 AM | 514 |
| Avenue P (![F](/src/mta_od_data/bullets/F.svg)) | 4,380 | 5,663 | 2,205 | 2,174 | 0 | 0 | 17,802 | 8:00 AM | 516 |
| Nereid Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 4,344 | 7,416 | 2,240 | 2,104 | 129 | 64 | 6,291 | 7:00 AM | 480 |
| Shepherd Av (![C](/src/mta_od_data/bullets/C.svg)) | 4,321 | 7,007 | 2,169 | 2,152 | 3 | 1 | 8,679 | 7:00 AM | 418 |
| Avenue X (![F](/src/mta_od_data/bullets/F.svg)) | 4,310 | 5,644 | 2,159 | 2,151 | 0 | 0 | 9,635 | 7:00 AM | 455 |
| Liberty Av (![C](/src/mta_od_data/bullets/C.svg)) | 4,293 | 6,360 | 2,176 | 2,117 | 3 | 1 | 16,111 | 7:00 AM | 380 |
| 111 St (![J](/src/mta_od_data/bullets/J.svg)) | 4,264 | 2,674 | 2,155 | 2,109 | 13 | 6 | 36,461 | 7:00 AM | 416 |
| 86 St (![N](/src/mta_od_data/bullets/N.svg)) | 4,194 | 4,951 | 2,138 | 2,056 | 98 | 49 | 9,200 | 7:00 AM | 424 |
| Cleveland St (![J](/src/mta_od_data/bullets/J.svg)) | 4,184 | 7,167 | 2,097 | 2,086 | 35 | 17 | 44,985 | 7:00 AM | 445 |
| 155 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | 4,183 | 7,411 | 2,134 | 2,049 | 0 | 0 | 80,771 | 8:00 AM | 399 |
| 121 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 4,169 | 5,187 | 2,096 | 2,073 | 89 | 44 | 36,599 | 8:00 AM | 362 |
| Bushwick Av-Aberdeen St (![L](/src/mta_od_data/bullets/L.svg)) | 4,168 | 4,463 | 2,068 | 2,100 | 1 | 0 | 56,846 | 7:00 AM | 348 |
| 155 St (![C](/src/mta_od_data/bullets/C.svg)) | 4,138 | 6,058 | 2,095 | 2,043 | 0 | 0 | 19,912 | 7:00 AM | 339 |
| 219 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 4,121 | 7,095 | 2,167 | 1,953 | 0 | 0 | 20,059 | 7:00 AM | 481 |
| 215 St (![1](/src/mta_od_data/bullets/1.svg)) | 4,065 | 3,978 | 2,032 | 2,033 | 0 | 0 | 38,781 | 7:00 AM | 467 |
| Van Siclen Av (![3](/src/mta_od_data/bullets/3.svg)) | 3,955 | 6,247 | 2,091 | 1,864 | 404 | 202 | 8,149 | 7:00 AM | 413 |
| Burke Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 3,914 | 6,994 | 2,005 | 1,909 | 0 | 0 | 30,885 | 7:00 AM | 398 |
| Bronx Park East (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 3,771 | 5,621 | 1,911 | 1,860 | 0 | 0 | 46,432 | 7:00 AM | 439 |
| Zerega Av (![6](/src/mta_od_data/bullets/6.svg)) | 3,703 | 5,609 | 1,877 | 1,826 | 0 | 0 | 24,743 | 7:00 AM | 419 |
| 21 St (![G](/src/mta_od_data/bullets/G.svg)) | 3,668 | 3,979 | 1,766 | 1,903 | 0 | 0 | 61,393 | 5:00 PM | 364 |
| 111 St (![A](/src/mta_od_data/bullets/A.svg)) | 3,613 | 5,852 | 1,834 | 1,779 | 0 | 0 | 10,683 | 7:00 AM | 416 |
| Beach 67 St (![A](/src/mta_od_data/bullets/A.svg)) | 3,462 | 7,314 | 1,756 | 1,706 | 0 | 0 | 13,098 | 7:00 AM | 314 |
| Alabama Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 3,414 | 4,598 | 1,733 | 1,681 | 37 | 19 | 53,183 | 7:00 AM | 324 |
| E 143 St-St Mary's St (![6](/src/mta_od_data/bullets/6.svg)) | 3,409 | 2,537 | 1,726 | 1,683 | 0 | 0 | 60,308 | 7:00 AM | 414 |
| Avenue U (![F](/src/mta_od_data/bullets/F.svg)) | 3,368 | 4,202 | 1,692 | 1,676 | 0 | 0 | 12,605 | 7:00 AM | 369 |
| Middletown Rd (![6](/src/mta_od_data/bullets/6.svg)) | 3,304 | 4,484 | 1,693 | 1,611 | 0 | 0 | 14,991 | 7:00 AM | 437 |
| 55 St (![D](/src/mta_od_data/bullets/D.svg)) | 3,164 | 4,573 | 1,600 | 1,564 | 0 | 0 | 51,768 | 8:00 AM | 353 |
| 104 St (![A](/src/mta_od_data/bullets/A.svg)) | 2,983 | 4,026 | 1,525 | 1,459 | 0 | 0 | 14,227 | 7:00 AM | 320 |
| Park Pl (![S](/src/mta_od_data/bullets/S.svg)) | 2,940 | 3,599 | 1,509 | 1,431 | 0 | 0 | 8,535 | 8:00 AM | 286 |
| Whitlock Av (![6](/src/mta_od_data/bullets/6.svg)) | 2,788 | 4,129 | 1,423 | 1,365 | 0 | 0 | 46,260 | 7:00 AM | 304 |
| Neptune Av (![F](/src/mta_od_data/bullets/F.svg)) | 2,667 | 3,329 | 1,317 | 1,349 | 0 | 0 | 8,448 | 7:00 AM | 312 |
| Avenue I (![F](/src/mta_od_data/bullets/F.svg)) | 2,575 | 4,313 | 1,303 | 1,272 | 0 | 0 | 25,082 | 8:00 AM | 272 |
| Beach 60 St (![A](/src/mta_od_data/bullets/A.svg)) | 2,473 | 6,481 | 1,272 | 1,201 | 0 | 0 | 11,292 | 7:00 AM | 234 |
| Beach 25 St (![A](/src/mta_od_data/bullets/A.svg)) | 2,182 | 5,646 | 1,138 | 1,044 | 0 | 0 | 7,807 | 7:00 AM | 237 |
| Cypress Hills (![J](/src/mta_od_data/bullets/J.svg)) | 1,964 | 4,818 | 1,000 | 964 | 38 | 19 | 39,785 | 7:00 AM | 217 |
| Bay Pkwy (![F](/src/mta_od_data/bullets/F.svg)) | 1,873 | 2,733 | 931 | 942 | 0 | 0 | 24,259 | 7:00 AM | 210 |
| Aqueduct-N Conduit Av (![A](/src/mta_od_data/bullets/A.svg)) | 1,753 | 3,039 | 888 | 865 | 311 | 155 | 25,508 | 5:00 PM | 178 |
| Beach 90 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 1,385 | 3,306 | 628 | 757 | 0 | 0 | 2,301 | 5:00 PM | 118 |
| Aqueduct Racetrack (![A](/src/mta_od_data/bullets/A.svg)) | 1,176 | 3,804 | 563 | 613 | 0 | 0 | 14,075 | 5:00 PM | 114 |
| Rockaway Park-Beach 116 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 1,175 | 1,909 | 646 | 529 | 0 | 0 | 0 | 7:00 AM | 99 |
| Beach 36 St (![A](/src/mta_od_data/bullets/A.svg)) | 1,132 | 3,129 | 585 | 547 | 0 | 0 | 9,770 | 7:00 AM | 123 |
| Beach 44 St (![A](/src/mta_od_data/bullets/A.svg)) | 1,063 | 2,279 | 553 | 510 | 0 | 0 | 10,687 | 7:00 AM | 108 |
| Beach 98 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 726 | 1,539 | 368 | 358 | 0 | 0 | 1,634 | 7:00 AM | 67 |
| Beach 105 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 491 | 747 | 248 | 243 | 0 | 0 | 1,170 | 7:00 AM | 54 |

</details>

## Charts

### Riders On and Off by Station

<details open>
<summary>Chart</summary>

![Riders On and Off by Station](by_station-riders.svg)

</details>
