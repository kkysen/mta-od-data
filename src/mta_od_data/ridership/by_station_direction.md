# Ridership by Station Direction

This report counts the riders getting on and off trains at each station, separately for each direction.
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

Produced by `mta-od-data ridership --by station-direction --markdown-out src/mta_od_data/ridership/by_station_direction.md`.

## Table

<details>
<summary>Table</summary>

| Station | Direction | On + Off, Aug-Dec 2025 | On + Off, 2019 | On, Aug-Dec 2025 | Off, Aug-Dec 2025 | Transfers On + Off, Aug-Dec 2025 | Riders Transferring, Aug-Dec 2025 | Staying On, Aug-Dec 2025 | Peak Hour | On + Off in Peak Hour, Aug-Dec 2025 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| Grand Central-42 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 174,995 | 229,528 | 77,456 | 97,539 | 93,238 | 72,452 | 126,786 | 5:00 PM | 18,820 |
| Times Sq-42 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 172,414 | 230,740 | 77,353 | 95,061 | 131,562 | 124,622 | 84,536 | 8:00 AM | 17,902 |
| Times Sq-42 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 161,987 | 215,497 | 89,516 | 72,472 | 118,524 | 114,232 | 96,842 | 5:00 PM | 17,003 |
| Grand Central-42 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 161,370 | 212,673 | 87,407 | 73,964 | 78,524 | 64,490 | 136,741 | 8:00 AM | 16,890 |
| Jackson Hts-Roosevelt Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 150,310 | 183,499 | 97,687 | 52,623 | 108,210 | 80,990 | 100,822 | 7:00 AM | 19,400 |
| Jackson Hts-Roosevelt Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 139,520 | 170,803 | 52,100 | 87,420 | 100,262 | 73,063 | 90,785 | 5:00 PM | 20,554 |
| 14 St-Union Sq (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 131,888 | 171,109 | 84,158 | 47,730 | 94,232 | 77,256 | 129,398 | 5:00 PM | 13,424 |
| 14 St-Union Sq (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 128,813 | 167,678 | 41,073 | 87,740 | 91,130 | 79,089 | 125,313 | 5:00 PM | 13,283 |
| Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 112,950 | 147,267 | 65,902 | 47,047 | 67,919 | 66,835 | 82,579 | 5:00 PM | 10,848 |
| Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 104,532 | 135,694 | 41,512 | 63,019 | 57,649 | 57,167 | 77,329 | 5:00 PM | 10,707 |
| 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 103,936 | 133,515 | 44,768 | 59,168 | 68,583 | 65,122 | 92,000 | 5:00 PM | 11,527 |
| 125 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 97,898 | 140,247 | 45,533 | 52,365 | 77,801 | 46,444 | 95,018 | 7:00 AM | 12,890 |
| 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 97,229 | 124,978 | 57,325 | 39,904 | 64,878 | 60,018 | 81,512 | 8:00 AM | 9,939 |
| 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Uptown | 94,599 | 133,518 | 52,189 | 42,410 | 47,840 | 43,135 | 117,747 | 5:00 PM | 9,453 |
| 96 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 92,076 | 123,057 | 50,131 | 41,945 | 62,404 | 34,715 | 89,390 | 8:00 AM | 11,215 |
| 42 St-PABT (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Downtown | 90,783 | 121,094 | 42,491 | 48,292 | 44,071 | 39,133 | 91,264 | 5:00 PM | 9,963 |
| 14 St-Union Sq (![L](/src/mta_od_data/bullets/L.svg)) | West Side | 89,430 | 104,426 | 19,849 | 69,582 | 73,381 | 73,381 | 41,894 | 8:00 AM | 11,449 |
| 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Downtown | 88,766 | 119,827 | 44,932 | 43,835 | 35,188 | 21,650 | 130,088 | 5:00 PM | 10,563 |
| 14 St-Union Sq (![L](/src/mta_od_data/bullets/L.svg)) | Brooklyn | 88,311 | 102,163 | 69,618 | 18,693 | 73,204 | 73,204 | 41,094 | 5:00 PM | 11,333 |
| 59 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 88,078 | 116,089 | 42,175 | 45,904 | 60,404 | 54,116 | 157,639 | 5:00 PM | 8,774 |
| Jay St-MetroTech (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 87,983 | 117,525 | 44,664 | 43,318 | 61,527 | 43,360 | 94,972 | 8:00 AM | 11,381 |
| 34 St-Herald Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 87,024 | 120,996 | 41,309 | 45,714 | 43,728 | 41,992 | 99,039 | 5:00 PM | 8,222 |
| 59 St-Columbus Circle (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Downtown | 83,079 | 110,346 | 47,491 | 35,588 | 45,270 | 32,678 | 110,558 | 5:00 PM | 8,209 |
| W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Downtown | 79,293 | 100,886 | 36,573 | 42,720 | 53,041 | 44,237 | 112,676 | 5:00 PM | 10,037 |
| 59 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 79,210 | 105,440 | 37,533 | 41,677 | 49,002 | 46,455 | 158,930 | 5:00 PM | 8,446 |
| 59 St-Columbus Circle (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Uptown | 78,903 | 105,759 | 34,511 | 44,391 | 40,257 | 28,910 | 103,776 | 5:00 PM | 6,574 |
| Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Uptown | 78,800 | 99,645 | 32,301 | 46,499 | 54,020 | 38,627 | 113,792 | 8:00 AM | 9,440 |
| Grand Central-42 St (![7](/src/mta_od_data/bullets/7.svg)) | Queens | 78,701 | 97,294 | 37,611 | 41,090 | 44,863 | 44,863 | 53,473 | 5:00 PM | 9,975 |
| Times Sq-42 St (![7](/src/mta_od_data/bullets/7.svg)) | Queens | 77,668 | 95,032 | 67,126 | 10,542 | 59,571 | 59,571 | 14,479 | 5:00 PM | 8,627 |
| 34 St-Herald Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 76,835 | 108,643 | 43,504 | 33,330 | 28,900 | 28,881 | 115,151 | 5:00 PM | 8,949 |
| 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Downtown | 75,458 | 108,107 | 29,064 | 46,394 | 30,263 | 30,263 | 134,674 | 5:00 PM | 9,019 |
| Jay St-MetroTech (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Outbound | 75,049 | 100,622 | 36,764 | 38,285 | 49,707 | 36,831 | 96,591 | 5:00 PM | 9,178 |
| 125 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | The Bronx | 74,216 | 106,932 | 41,029 | 33,187 | 54,963 | 35,025 | 98,736 | 5:00 PM | 8,671 |
| Atlantic Av (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 73,785 | 92,031 | 27,666 | 46,119 | 59,623 | 48,311 | 71,085 | 8:00 AM | 11,137 |
| Lexington Av/63 St (![M](/src/mta_od_data/bullets/M.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Downtown | 71,417 | 92,556 | 24,224 | 47,194 | 56,187 | 44,829 | 88,849 | 8:00 AM | 8,425 |
| 34 St-Penn Station (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Uptown | 71,031 | 91,080 | 41,221 | 29,810 | 1,844 | 1,384 | 88,023 | 8:00 AM | 6,923 |
| 34 St-Penn Station (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Downtown | 70,524 | 90,055 | 31,374 | 39,150 | 924 | 924 | 94,605 | 5:00 PM | 8,075 |
| 42 St-PABT (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Uptown | 70,332 | 93,149 | 37,962 | 32,370 | 27,173 | 26,185 | 96,874 | 5:00 PM | 7,192 |
| 96 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 69,080 | 91,490 | 30,304 | 38,776 | 39,614 | 23,320 | 100,200 | 5:00 PM | 7,768 |
| Grand Central-42 St (![7](/src/mta_od_data/bullets/7.svg)) | Hudson Yards | 67,370 | 82,815 | 34,136 | 33,234 | 38,873 | 38,873 | 49,248 | 8:00 AM | 8,749 |
| 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Downtown | 67,022 | 88,212 | 36,536 | 30,487 | 28,281 | 28,281 | 144,533 | 5:00 PM | 8,036 |
| 34 St-Penn Station (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 66,783 | 98,105 | 40,975 | 25,809 | 5,773 | 3,100 | 128,338 | 5:00 PM | 7,565 |
| Lexington Av/63 St (![M](/src/mta_od_data/bullets/M.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Uptown & Queens | 66,139 | 86,674 | 46,349 | 19,790 | 48,242 | 42,243 | 91,767 | 5:00 PM | 8,338 |
| 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Uptown | 65,760 | 86,973 | 32,491 | 33,269 | 27,170 | 27,170 | 136,667 | 5:00 PM | 6,055 |
| Atlantic Av (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 65,713 | 81,482 | 40,366 | 25,347 | 50,288 | 37,808 | 74,046 | 5:00 PM | 8,172 |
| Times Sq-42 St (![7](/src/mta_od_data/bullets/7.svg)) | Hudson Yards | 64,975 | 78,033 | 10,929 | 54,046 | 49,386 | 49,374 | 14,573 | 8:00 AM | 7,175 |
| 72 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 64,796 | 83,727 | 22,922 | 41,874 | 31,273 | 16,419 | 129,294 | 5:00 PM | 6,558 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Downtown | 64,271 | 82,754 | 22,725 | 41,547 | 48,237 | 37,331 | 110,057 | 8:00 AM | 7,260 |
| Atlantic Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 64,194 | 83,731 | 34,351 | 29,843 | 49,865 | 47,531 | 64,103 | 8:00 AM | 8,019 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Outbound | 63,370 | 82,013 | 40,898 | 22,472 | 46,481 | 36,453 | 116,365 | 5:00 PM | 7,402 |
| 14 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 62,563 | 81,474 | 37,948 | 24,614 | 45,266 | 37,013 | 105,219 | 5:00 PM | 6,849 |
| W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Uptown | 62,540 | 80,210 | 36,252 | 26,288 | 37,719 | 36,504 | 119,806 | 8:00 AM | 6,160 |
| 86 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 62,137 | 77,790 | 40,691 | 21,445 | 23,687 | 12,528 | 137,942 | 8:00 AM | 7,706 |
| 34 St-Penn Station (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 61,202 | 90,494 | 24,264 | 36,938 | 426 | 426 | 124,951 | 8:00 AM | 6,424 |
| 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Uptown | 60,590 | 82,685 | 28,801 | 31,789 | 8,376 | 8,244 | 137,370 | 8:00 AM | 6,234 |
| 86 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 58,911 | 72,797 | 19,280 | 39,630 | 19,458 | 10,413 | 130,573 | 5:00 PM | 6,517 |
| 74 St-Broadway (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 57,777 | 66,350 | 11,302 | 46,475 | 49,427 | 49,427 | 53,536 | 7:00 AM | 5,902 |
| Fulton St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Downtown | 57,183 | 79,744 | 10,102 | 47,081 | 25,273 | 25,273 | 58,245 | 8:00 AM | 5,658 |
| 51 St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 56,394 | 75,915 | 33,643 | 22,752 | 29,560 | 29,560 | 53,674 | 5:00 PM | 5,517 |
| Lexington Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Downtown | 56,007 | 74,534 | 18,689 | 37,318 | 31,702 | 31,702 | 92,787 | 8:00 AM | 7,011 |
| 51 St (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 55,550 | 74,829 | 25,958 | 29,593 | 29,112 | 29,112 | 58,829 | 5:00 PM | 5,657 |
| 74 St-Broadway (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 54,526 | 62,968 | 40,927 | 13,600 | 45,507 | 45,462 | 69,014 | 5:00 PM | 6,830 |
| Chambers St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 54,228 | 71,530 | 29,369 | 24,859 | 37,859 | 21,195 | 81,657 | 5:00 PM | 7,098 |
| W 4 St-Wash Sq (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Uptown | 54,196 | 71,201 | 25,641 | 28,555 | 38,553 | 36,827 | 71,187 | 5:00 PM | 5,081 |
| Fulton St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Uptown | 52,485 | 73,001 | 42,803 | 9,682 | 19,696 | 19,696 | 69,670 | 5:00 PM | 6,167 |
| 14 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 51,692 | 67,443 | 20,114 | 31,578 | 34,266 | 28,225 | 105,369 | 8:00 AM | 4,966 |
| Lexington Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Queens | 50,872 | 68,331 | 30,420 | 20,452 | 26,735 | 26,735 | 86,137 | 5:00 PM | 6,125 |
| Flushing-Main St (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 50,494 | 59,545 | 50,494 | 0 | 0 | 0 | 0 | 8:00 AM | 5,491 |
| W 4 St-Wash Sq (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Downtown | 50,490 | 64,948 | 23,647 | 26,843 | 34,684 | 34,600 | 76,903 | 5:00 PM | 5,411 |
| Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 50,479 | 64,776 | 16,394 | 34,085 | 34,600 | 33,861 | 49,813 | 8:00 AM | 6,610 |
| Fulton St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 50,320 | 70,584 | 18,522 | 31,798 | 28,617 | 28,617 | 60,118 | 8:00 AM | 6,160 |
| DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 50,206 | 64,013 | 26,851 | 23,355 | 30,711 | 16,529 | 93,323 | 8:00 AM | 7,689 |
| 14 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Downtown | 49,443 | 59,444 | 14,921 | 34,523 | 22,253 | 21,317 | 88,826 | 5:00 PM | 4,993 |
| 72 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 49,413 | 63,228 | 33,531 | 15,883 | 16,043 | 8,804 | 136,656 | 8:00 AM | 6,023 |
| DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 49,064 | 62,631 | 22,656 | 26,409 | 29,096 | 15,722 | 91,673 | 6:00 PM | 6,100 |
| Atlantic Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Outbound | 48,884 | 64,008 | 27,278 | 21,606 | 35,588 | 35,588 | 61,143 | 5:00 PM | 6,155 |
| Queensboro Plaza (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 48,639 | 57,414 | 18,024 | 30,615 | 41,714 | 35,331 | 60,551 | 8:00 AM | 5,286 |
| Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Downtown | 48,326 | 59,136 | 29,749 | 18,577 | 23,132 | 23,060 | 130,672 | 5:00 PM | 5,456 |
| Fulton St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Brooklyn | 48,280 | 67,662 | 31,120 | 17,161 | 25,595 | 25,595 | 59,286 | 5:00 PM | 6,109 |
| Flushing-Main St (![7](/src/mta_od_data/bullets/7.svg)) | Last Stop | 47,978 | 56,607 | 0 | 47,978 | 0 | 0 | 0 | 5:00 PM | 5,400 |
| Chambers St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 47,806 | 63,448 | 21,101 | 26,705 | 31,383 | 17,957 | 78,161 | 8:00 AM | 7,227 |
| Hoyt-Schermerhorn Sts (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Queens | 45,700 | 56,771 | 16,214 | 29,486 | 34,536 | 28,908 | 89,844 | 5:00 PM | 5,245 |
| Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Queens | 45,071 | 57,310 | 31,906 | 13,165 | 30,283 | 30,283 | 40,511 | 5:00 PM | 6,184 |
| 14 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Uptown | 45,003 | 53,870 | 31,917 | 13,086 | 19,138 | 18,687 | 83,741 | 5:00 PM | 4,368 |
| 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 44,760 | 57,277 | 22,241 | 22,519 | 15,581 | 9,217 | 99,279 | 8:00 AM | 4,594 |
| Hoyt-Schermerhorn Sts (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Westbound | 42,872 | 53,280 | 27,935 | 14,937 | 32,598 | 27,939 | 93,251 | 8:00 AM | 4,787 |
| 59 St-Columbus Circle (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 41,794 | 55,451 | 20,459 | 21,336 | 19,917 | 19,917 | 56,014 | 5:00 PM | 3,965 |
| 59 St-Columbus Circle (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 40,928 | 54,245 | 18,487 | 22,440 | 15,411 | 15,411 | 62,790 | 5:00 PM | 4,003 |
| 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 39,967 | 51,109 | 19,056 | 20,910 | 8,000 | 5,427 | 89,405 | 5:00 PM | 4,567 |
| 36 St (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 39,407 | 46,200 | 23,351 | 16,057 | 25,794 | 13,845 | 86,260 | 8:00 AM | 4,682 |
| Forest Hills-71 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 39,164 | 51,406 | 29,024 | 10,140 | 15,968 | 9,574 | 84,966 | 8:00 AM | 4,912 |
| 125 St (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Uptown | 39,031 | 54,659 | 14,864 | 24,167 | 17,536 | 9,787 | 82,811 | 5:00 PM | 4,451 |
| Franklin Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 38,756 | 52,106 | 20,419 | 18,337 | 26,832 | 16,697 | 65,695 | 8:00 AM | 6,275 |
| Queens Plaza (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 38,308 | 45,903 | 22,006 | 16,302 | 23,127 | 11,849 | 128,828 | 8:00 AM | 6,265 |
| Forest Hills-71 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 36,534 | 47,950 | 8,906 | 27,628 | 13,750 | 8,465 | 76,281 | 5:00 PM | 4,210 |
| 6 Av (![L](/src/mta_od_data/bullets/L.svg)) | West Side | 36,477 | 43,379 | 4,926 | 31,551 | 26,181 | 26,181 | 30,192 | 8:00 AM | 3,750 |
| 8 Av (![L](/src/mta_od_data/bullets/L.svg)) | Last Stop | 35,118 | 40,559 | 0 | 35,118 | 19,734 | 19,734 | 0 | 8:00 AM | 3,445 |
| 6 Av (![L](/src/mta_od_data/bullets/L.svg)) | Brooklyn | 34,916 | 41,138 | 30,560 | 4,355 | 24,518 | 24,518 | 29,228 | 5:00 PM | 4,263 |
| Sutphin Blvd-Archer Av-JFK (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 34,289 | 37,035 | 34,206 | 83 | 7,962 | 7,962 | 29,772 | 7:00 AM | 3,101 |
| Sutphin Blvd-Archer Av-JFK (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Jamaica | 33,690 | 38,719 | 2,780 | 30,910 | 13,342 | 10,652 | 24,836 | 5:00 PM | 4,119 |
| 8 Av (![L](/src/mta_od_data/bullets/L.svg)) | Brooklyn | 33,583 | 38,752 | 33,583 | 0 | 18,798 | 18,798 | 0 | 5:00 PM | 4,086 |
| Brooklyn Bridge-City Hall (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 33,131 | 46,846 | 24,934 | 8,196 | 12,351 | 8,180 | 104,277 | 5:00 PM | 3,535 |
| Queensboro Plaza (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Manhattan | 33,107 | 39,313 | 21,387 | 11,721 | 28,160 | 28,160 | 37,244 | 8:00 AM | 4,594 |
| Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 32,513 | 42,814 | 13,486 | 19,026 | 24,967 | 24,967 | 60,116 | 8:00 AM | 3,938 |
| Bleecker St (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 31,729 | 39,665 | 26,575 | 5,154 | 19,016 | 19,016 | 23,681 | 5:00 PM | 2,793 |
| Franklin Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Outbound | 31,659 | 42,731 | 14,543 | 17,115 | 19,861 | 13,087 | 63,294 | 6:00 PM | 3,756 |
| Grand Central-42 St (![S](/src/mta_od_data/bullets/S.svg)) | Times Square | 31,587 | 42,366 | 31,587 | 0 | 9,988 | 9,988 | 0 | 5:00 PM | 4,142 |
| Times Sq-42 St (![S](/src/mta_od_data/bullets/S.svg)) | Last Stop | 31,587 | 42,366 | 0 | 31,587 | 22,163 | 22,163 | 0 | 5:00 PM | 4,367 |
| Queensboro Plaza (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 31,498 | 37,363 | 20,435 | 11,063 | 23,668 | 23,668 | 75,477 | 5:00 PM | 4,328 |
| 36 St (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 31,354 | 36,424 | 11,927 | 19,428 | 17,813 | 9,854 | 86,200 | 5:00 PM | 4,320 |
| Bedford Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 31,221 | 28,189 | 23,519 | 7,702 | 0 | 0 | 80,939 | 8:00 AM | 4,004 |
| 14 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Uptown | 31,107 | 38,741 | 15,354 | 15,752 | 18,824 | 18,824 | 59,773 | 5:00 PM | 2,697 |
| 149 St-Hostos (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 30,994 | 46,198 | 15,690 | 15,304 | 26,550 | 20,430 | 49,464 | 5:00 PM | 3,668 |
| 125 St (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Downtown | 30,695 | 42,991 | 20,037 | 10,658 | 9,763 | 5,900 | 94,753 | 8:00 AM | 3,494 |
| Kew Gardens-Union Tpke (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 30,682 | 42,359 | 22,061 | 8,622 | 11,409 | 6,378 | 71,072 | 8:00 AM | 4,443 |
| Bleecker St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 30,643 | 37,716 | 4,765 | 25,878 | 18,058 | 18,058 | 19,031 | 5:00 PM | 3,396 |
| Bedford Av (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 30,629 | 27,770 | 6,628 | 24,001 | 0 | 0 | 78,453 | 6:00 PM | 3,845 |
| Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Uptown | 30,305 | 39,206 | 17,743 | 12,562 | 8,570 | 8,386 | 69,733 | 5:00 PM | 2,787 |
| Broadway Junction (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 30,198 | 41,625 | 20,605 | 9,593 | 26,545 | 24,931 | 37,427 | 7:00 AM | 4,185 |
| Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Downtown | 30,023 | 39,022 | 11,074 | 18,949 | 7,855 | 7,855 | 79,989 | 5:00 PM | 3,330 |
| Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 29,943 | 39,102 | 14,086 | 15,857 | 19,556 | 19,556 | 61,812 | 5:00 PM | 3,821 |
| Jamaica Center (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 29,855 | 42,503 | 29,855 | 0 | 4,985 | 4,985 | 0 | 7:00 AM | 3,664 |
| Queensboro Plaza (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Astoria | 29,545 | 34,943 | 11,244 | 18,301 | 24,786 | 24,621 | 36,896 | 5:00 PM | 3,934 |
| 50 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Downtown | 29,435 | 35,428 | 13,128 | 16,307 | 9,328 | 7,484 | 66,802 | 8:00 AM | 2,261 |
| Court Sq (![G](/src/mta_od_data/bullets/G.svg)) | Brooklyn | 29,394 | 33,988 | 29,394 | 0 | 26,206 | 26,206 | 0 | 6:00 PM | 2,886 |
| Broadway Junction (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 29,317 | 40,047 | 8,483 | 20,834 | 25,723 | 24,616 | 35,141 | 5:00 PM | 3,649 |
| Crown Hts-Utica Av (![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 29,145 | 40,958 | 22,756 | 6,390 | 10,161 | 5,154 | 14,416 | 8:00 AM | 4,070 |
| 5 Av (![7](/src/mta_od_data/bullets/7.svg)) | Queens | 28,846 | 36,118 | 20,902 | 7,944 | 13,643 | 13,643 | 73,661 | 5:00 PM | 3,673 |
| Court Sq (![G](/src/mta_od_data/bullets/G.svg)) | Last Stop | 28,727 | 33,219 | 0 | 28,727 | 25,309 | 25,309 | 0 | 8:00 AM | 3,015 |
| 59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 28,508 | 33,073 | 16,325 | 12,183 | 17,192 | 10,331 | 44,001 | 7:00 AM | 4,088 |
| Court Sq-23 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Outbound | 28,192 | 34,086 | 11,149 | 17,043 | 16,077 | 16,077 | 99,514 | 5:00 PM | 4,041 |
| Court Sq-23 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 28,156 | 33,916 | 16,347 | 11,809 | 15,772 | 15,772 | 113,758 | 8:00 AM | 3,969 |
| Brooklyn Bridge-City Hall (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 28,058 | 39,904 | 6,425 | 21,632 | 8,308 | 5,732 | 98,901 | 8:00 AM | 2,896 |
| Lorimer St (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 27,807 | 30,385 | 17,911 | 9,896 | 17,575 | 17,575 | 70,731 | 8:00 AM | 3,517 |
| Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 27,783 | 36,266 | 7,092 | 20,691 | 20,678 | 20,678 | 13,913 | 8:00 AM | 3,425 |
| Jamaica Center (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Last Stop | 27,616 | 39,280 | 0 | 27,616 | 4,985 | 4,985 | 0 | 6:00 PM | 2,763 |
| Lorimer St (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 27,577 | 30,159 | 10,288 | 17,289 | 16,819 | 16,819 | 67,792 | 5:00 PM | 3,430 |
| 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) | Downtown | 27,344 | 34,048 | 26,475 | 869 | 498 | 498 | 36,145 | 5:00 PM | 3,346 |
| 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) | Uptown | 27,318 | 34,025 | 753 | 26,565 | 498 | 498 | 35,287 | 8:00 AM | 3,091 |
| Queens Plaza (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 26,880 | 31,274 | 10,496 | 16,384 | 11,685 | 6,128 | 111,500 | 5:00 PM | 3,552 |
| 145 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Downtown | 26,282 | 38,264 | 12,741 | 13,541 | 17,085 | 15,031 | 34,726 | 8:00 AM | 3,759 |
| 14 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Downtown | 25,972 | 32,301 | 11,317 | 14,655 | 13,211 | 13,211 | 61,234 | 5:00 PM | 3,067 |
| Delancey St-Essex St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Inbound | 25,699 | 31,769 | 11,481 | 14,217 | 12,099 | 11,755 | 35,787 | 5:00 PM | 2,612 |
| 50 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Uptown | 25,535 | 30,302 | 14,260 | 11,274 | 5,671 | 5,656 | 77,942 | 5:00 PM | 2,269 |
| 34 St-Hudson Yards (![7](/src/mta_od_data/bullets/7.svg)) | Queens | 25,502 | 21,612 | 0 | 25,502 | 0 | 0 | 0 | 8:00 AM | 3,766 |
| 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 25,431 | 27,390 | 8,452 | 16,978 | 88 | 88 | 48,869 | 5:00 PM | 2,547 |
| 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 25,360 | 27,322 | 16,734 | 8,626 | 88 | 88 | 59,777 | 5:00 PM | 2,633 |
| 168 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 25,072 | 31,792 | 21,363 | 3,709 | 12,410 | 11,480 | 26,847 | 5:00 PM | 2,326 |
| 34 St-Hudson Yards (![7](/src/mta_od_data/bullets/7.svg)) | Last Stop | 25,021 | 21,194 | 25,021 | 0 | 0 | 0 | 0 | 5:00 PM | 4,508 |
| Myrtle-Wyckoff Avs (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 25,009 | 27,755 | 20,113 | 4,896 | 8,624 | 8,624 | 30,798 | 8:00 AM | 3,102 |
| 1 Av (![L](/src/mta_od_data/bullets/L.svg)) | Brooklyn | 24,950 | 20,895 | 8,320 | 16,630 | 0 | 0 | 94,134 | 5:00 PM | 2,826 |
| Junction Blvd (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 24,896 | 25,370 | 20,619 | 4,277 | 2,562 | 1,625 | 75,912 | 7:00 AM | 3,864 |
| 145 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 24,690 | 35,015 | 14,301 | 10,389 | 15,202 | 14,021 | 41,623 | 8:00 AM | 2,900 |
| Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 24,663 | 32,258 | 18,515 | 6,149 | 18,559 | 18,559 | 13,417 | 5:00 PM | 3,095 |
| 23 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Uptown | 24,638 | 32,887 | 14,567 | 10,071 | 0 | 0 | 65,056 | 8:00 AM | 2,872 |
| 5 Av (![7](/src/mta_od_data/bullets/7.svg)) | Hudson Yards | 24,588 | 30,472 | 4,911 | 19,676 | 11,886 | 11,886 | 63,708 | 8:00 AM | 2,974 |
| 77 St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 24,567 | 28,698 | 19,319 | 5,248 | 26 | 26 | 55,565 | 4:00 PM | 2,595 |
| 161 St-Yankee Stadium (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 24,563 | 35,044 | 6,841 | 17,722 | 13,302 | 13,302 | 40,813 | 6:00 PM | 2,603 |
| Fulton St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 24,320 | 34,363 | 16,077 | 8,243 | 9,833 | 9,833 | 47,026 | 5:00 PM | 2,402 |
| Chambers St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 24,302 | 36,393 | 12,239 | 12,063 | 3,468 | 3,468 | 66,578 | 8:00 AM | 2,742 |
| Myrtle-Wyckoff Avs (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 24,246 | 26,989 | 4,896 | 19,350 | 8,649 | 8,649 | 28,192 | 5:00 PM | 2,761 |
| 5 Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Queens | 24,192 | 40,578 | 9,158 | 15,034 | 7,092 | 3,629 | 97,431 | 8:00 AM | 2,844 |
| Broadway Junction (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 24,167 | 31,883 | 14,983 | 9,184 | 22,145 | 22,145 | 13,602 | 7:00 AM | 2,594 |
| Court Sq (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 23,864 | 27,087 | 14,802 | 9,062 | 15,966 | 15,966 | 71,738 | 5:00 PM | 2,935 |
| Chambers St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Brooklyn | 23,707 | 35,323 | 10,707 | 13,000 | 5,202 | 5,202 | 65,740 | 5:00 PM | 2,883 |
| 23 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Downtown | 23,705 | 31,494 | 9,350 | 14,355 | 0 | 0 | 66,538 | 5:00 PM | 2,998 |
| 23 St-Baruch College (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 23,543 | 33,569 | 13,481 | 10,062 | 0 | 0 | 53,150 | 5:00 PM | 2,377 |
| Junction Blvd (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 23,438 | 23,488 | 3,807 | 19,631 | 1,252 | 970 | 73,596 | 5:00 PM | 3,256 |
| Delancey St-Essex St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Brooklyn | 23,431 | 29,532 | 13,899 | 9,532 | 12,731 | 12,706 | 37,949 | 5:00 PM | 2,745 |
| 77 St (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 23,387 | 27,289 | 4,534 | 18,853 | 26 | 26 | 55,280 | 8:00 AM | 2,425 |
| Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 23,298 | 30,344 | 16,421 | 6,877 | 6,960 | 3,598 | 25,245 | 7:00 AM | 3,238 |
| 50 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 23,253 | 30,733 | 9,979 | 13,274 | 0 | 0 | 75,252 | 5:00 PM | 2,433 |
| 33 St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 23,226 | 32,593 | 9,539 | 13,687 | 0 | 0 | 64,913 | 8:00 AM | 2,586 |
| 23 St-Baruch College (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 23,211 | 33,147 | 9,646 | 13,565 | 0 | 0 | 57,860 | 8:00 AM | 2,292 |
| Court Sq (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 23,101 | 25,999 | 8,463 | 14,637 | 15,629 | 15,629 | 63,938 | 8:00 AM | 2,975 |
| Broadway Junction (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 22,942 | 31,141 | 7,365 | 15,576 | 21,806 | 21,806 | 11,051 | 7:00 AM | 2,495 |
| 33 St (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 22,893 | 32,195 | 13,577 | 9,316 | 0 | 0 | 60,404 | 5:00 PM | 2,585 |
| 1 Av (![L](/src/mta_od_data/bullets/L.svg)) | West Side | 22,731 | 19,117 | 15,184 | 7,547 | 0 | 0 | 96,911 | 8:00 AM | 2,825 |
| 168 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 22,671 | 28,674 | 3,593 | 19,078 | 10,132 | 10,021 | 25,785 | 8:00 AM | 1,962 |
| 68 St-Hunter College (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 22,596 | 27,633 | 16,718 | 5,878 | 131 | 131 | 69,005 | 5:00 PM | 2,269 |
| Nevins St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Outbound | 22,218 | 29,940 | 10,349 | 11,869 | 14,440 | 7,358 | 72,399 | 6:00 PM | 2,640 |
| Mets-Willets Point (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 22,203 | 22,419 | 7,048 | 15,155 | 13,161 | 6,785 | 40,930 | 2:00 PM | 3,566 |
| Broadway Junction (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 22,163 | 29,304 | 8,858 | 13,304 | 20,184 | 20,168 | 12,774 | 5:00 PM | 2,293 |
| 149 St-Hostos (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 22,143 | 33,038 | 9,838 | 12,305 | 17,671 | 17,384 | 57,516 | 8:00 AM | 1,981 |
| Crown Hts-Utica Av (![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg)) | Outbound | 22,011 | 30,843 | 3,579 | 18,432 | 4,927 | 2,537 | 15,295 | 4:00 PM | 2,982 |
| 161 St-Yankee Stadium (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 21,955 | 31,034 | 15,436 | 6,519 | 11,227 | 11,227 | 44,239 | 7:00 AM | 1,864 |
| Fulton St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Brooklyn | 21,901 | 31,380 | 7,816 | 14,085 | 6,224 | 6,224 | 43,945 | 5:00 PM | 2,141 |
| Park Pl (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Brooklyn | 21,899 | 31,935 | 5,551 | 16,348 | 5,972 | 5,972 | 52,478 | 8:00 AM | 2,474 |
| Metropolitan Av (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 21,861 | 24,109 | 10,475 | 11,386 | 17,284 | 17,284 | 19,745 | 8:00 AM | 1,949 |
| 68 St-Hunter College (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 21,739 | 26,498 | 4,900 | 16,840 | 131 | 131 | 69,233 | 8:00 AM | 2,482 |
| Metropolitan Av (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 21,645 | 23,928 | 10,457 | 11,188 | 17,110 | 17,110 | 19,308 | 6:00 PM | 2,174 |
| 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) | Downtown | 21,510 | 28,148 | 21,510 | 0 | 28 | 28 | 15,504 | 8:00 AM | 3,329 |
| Delancey St-Essex St (![F](/src/mta_od_data/bullets/F.svg)) | Brooklyn | 21,493 | 25,418 | 7,497 | 13,996 | 7,229 | 7,229 | 51,979 | 5:00 PM | 2,253 |
| Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Brooklyn | 21,401 | 28,049 | 7,486 | 13,915 | 0 | 0 | 50,336 | 5:00 PM | 2,256 |
| 50 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 21,291 | 28,380 | 12,118 | 9,173 | 0 | 0 | 67,299 | 5:00 PM | 2,446 |
| Myrtle Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Outbound | 21,118 | 27,909 | 12,042 | 9,076 | 10,575 | 10,012 | 32,331 | 8:00 AM | 2,554 |
| 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) | Uptown | 21,070 | 27,582 | 0 | 21,070 | 28 | 28 | 14,970 | 5:00 PM | 2,486 |
| Delancey St-Essex St (![F](/src/mta_od_data/bullets/F.svg)) | Uptown | 21,043 | 24,628 | 12,281 | 8,763 | 6,654 | 6,654 | 52,778 | 6:00 PM | 1,738 |
| 3 Av-149 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 20,907 | 31,134 | 15,199 | 5,708 | 5,489 | 2,786 | 54,622 | 7:00 AM | 3,850 |
| Broadway Junction (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Outbound | 20,899 | 28,514 | 14,571 | 6,328 | 19,848 | 19,836 | 11,086 | 5:00 PM | 2,502 |
| 161 St-Yankee Stadium (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Northbound | 20,857 | 30,531 | 7,722 | 13,135 | 13,135 | 13,135 | 24,145 | 5:00 PM | 2,041 |
| Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Uptown | 20,826 | 27,314 | 13,082 | 7,744 | 385 | 192 | 51,208 | 8:00 AM | 1,935 |
| Kew Gardens-Union Tpke (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Jamaica | 20,810 | 29,580 | 3,721 | 17,089 | 2,350 | 1,848 | 66,095 | 5:00 PM | 2,478 |
| Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 20,796 | 26,935 | 5,790 | 15,006 | 4,725 | 2,480 | 25,445 | 5:00 PM | 2,503 |
| Park Pl (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 19,993 | 29,317 | 15,628 | 4,365 | 3,825 | 3,825 | 58,738 | 5:00 PM | 2,639 |
| 59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 19,795 | 22,194 | 8,052 | 11,743 | 8,866 | 6,168 | 46,293 | 6:00 PM | 2,688 |
| 161 St-Yankee Stadium (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 19,762 | 28,578 | 13,703 | 6,060 | 11,394 | 11,394 | 25,572 | 8:00 AM | 1,705 |
| Bowling Green (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Uptown | 19,658 | 30,830 | 14,825 | 4,833 | 115 | 58 | 54,277 | 5:00 PM | 2,399 |
| Myrtle Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 19,651 | 26,033 | 8,530 | 11,122 | 10,322 | 9,885 | 32,153 | 8:00 AM | 2,847 |
| Coney Island-Stillwell Av (![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 19,641 | 23,560 | 19,641 | 0 | 8,213 | 8,213 | 0 | 8:00 AM | 1,916 |
| 149 St-Hostos (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 19,521 | 29,036 | 9,007 | 10,513 | 14,555 | 14,555 | 49,162 | 8:00 AM | 1,685 |
| Grand Central-42 St (![S](/src/mta_od_data/bullets/S.svg)) | Last Stop | 19,406 | 26,075 | 0 | 19,406 | 6,822 | 6,822 | 0 | 9:00 AM | 2,460 |
| Times Sq-42 St (![S](/src/mta_od_data/bullets/S.svg)) | Grand Central | 19,406 | 26,075 | 19,406 | 0 | 10,826 | 10,826 | 0 | 9:00 AM | 2,637 |
| Bowling Green (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Downtown | 19,177 | 30,136 | 4,491 | 14,687 | 0 | 0 | 43,160 | 8:00 AM | 2,290 |
| Canal St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Uptown | 19,078 | 28,166 | 12,034 | 7,045 | 3,612 | 1,836 | 82,078 | 5:00 PM | 2,058 |
| Coney Island-Stillwell Av (![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Last Stop | 18,618 | 22,395 | 0 | 18,618 | 8,213 | 8,213 | 0 | 5:00 PM | 1,713 |
| 66 St-Lincoln Center (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 18,551 | 26,331 | 12,947 | 5,604 | 4 | 4 | 64,402 | 3:00 PM | 1,779 |
| 23 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Downtown | 18,342 | 25,856 | 7,855 | 10,487 | 13 | 13 | 55,768 | 5:00 PM | 1,754 |
| 23 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Uptown | 18,232 | 25,708 | 10,203 | 8,029 | 13 | 13 | 58,582 | 5:00 PM | 1,718 |
| 23 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 18,017 | 27,672 | 10,486 | 7,531 | 0 | 0 | 35,877 | 5:00 PM | 2,085 |
| 103 St-Corona Plaza (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 17,944 | 19,757 | 16,347 | 1,597 | 0 | 0 | 53,535 | 7:00 AM | 2,550 |
| 4 Av-9 St (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 17,940 | 21,779 | 8,350 | 9,590 | 12,764 | 12,764 | 33,329 | 8:00 AM | 1,861 |
| 4 Av-9 St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Northbound | 17,845 | 21,556 | 12,390 | 5,455 | 12,178 | 12,178 | 32,842 | 8:00 AM | 1,995 |
| 66 St-Lincoln Center (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 17,760 | 25,203 | 4,909 | 12,851 | 4 | 4 | 68,427 | 5:00 PM | 1,695 |
| Canal St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Downtown | 17,740 | 26,251 | 5,885 | 11,855 | 1,891 | 975 | 82,105 | 5:00 PM | 1,880 |
| 149 St-Hostos (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 17,553 | 26,124 | 10,610 | 6,943 | 12,784 | 12,784 | 47,925 | 4:00 PM | 1,878 |
| 5 Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Downtown | 17,302 | 31,560 | 11,173 | 6,129 | 166 | 166 | 105,347 | 5:00 PM | 2,872 |
| Borough Hall (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 17,179 | 25,715 | 8,970 | 8,210 | 3,026 | 3,026 | 50,140 | 8:00 AM | 2,655 |
| 61 St-Woodside (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 17,153 | 21,540 | 11,526 | 5,627 | 2,246 | 2,246 | 72,353 | 8:00 AM | 2,107 |
| 61 St-Woodside (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 17,105 | 21,448 | 5,758 | 11,347 | 2,246 | 2,246 | 76,813 | 5:00 PM | 1,754 |
| 28 St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 16,939 | 20,927 | 6,956 | 9,983 | 0 | 0 | 64,469 | 8:00 AM | 1,744 |
| E 180 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 16,930 | 23,993 | 10,647 | 6,283 | 10,516 | 5,597 | 30,542 | 7:00 AM | 3,129 |
| 28 St (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 16,828 | 20,803 | 9,959 | 6,869 | 0 | 0 | 59,761 | 5:00 PM | 1,829 |
| Nostrand Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 16,822 | 21,561 | 3,891 | 12,931 | 2,242 | 1,607 | 67,817 | 5:00 PM | 2,023 |
| 168 St-Washington Hts (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 16,641 | 21,825 | 7,813 | 8,828 | 10,393 | 10,393 | 28,097 | 7:00 AM | 1,476 |
| Utica Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 16,597 | 23,116 | 12,480 | 4,117 | 4,367 | 2,550 | 58,932 | 8:00 AM | 2,753 |
| 23 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 16,554 | 25,379 | 6,341 | 10,213 | 0 | 0 | 39,429 | 5:00 PM | 1,594 |
| Wall St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Brooklyn | 16,348 | 26,851 | 3,269 | 13,079 | 0 | 0 | 38,682 | 8:00 AM | 2,093 |
| 90 St-Elmhurst Av (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 16,298 | 17,588 | 13,280 | 3,018 | 5 | 5 | 80,370 | 7:00 AM | 1,987 |
| Woodhaven Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 16,032 | 22,163 | 13,246 | 2,786 | 0 | 0 | 20,107 | 7:00 AM | 1,903 |
| WTC Cortlandt (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 15,989 | 16,041 | 14,334 | 1,654 | 0 | 0 | 17,816 | 5:00 PM | 2,412 |
| Grand Av-Newtown (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 15,926 | 19,583 | 13,804 | 2,122 | 0 | 0 | 31,232 | 7:00 AM | 2,421 |
| 103 St-Corona Plaza (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 15,920 | 17,595 | 1,192 | 14,729 | 0 | 0 | 41,512 | 5:00 PM | 2,228 |
| Wall St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 15,913 | 26,086 | 12,499 | 3,415 | 0 | 0 | 42,771 | 5:00 PM | 2,275 |
| Woodhaven Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 15,868 | 21,933 | 2,633 | 13,235 | 0 | 0 | 24,134 | 5:00 PM | 1,967 |
| Grand Av-Newtown (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 15,810 | 19,453 | 2,064 | 13,747 | 0 | 0 | 35,305 | 6:00 PM | 1,930 |
| Vernon Blvd-Jackson Av (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 15,792 | 16,979 | 11,960 | 3,832 | 7 | 7 | 70,523 | 8:00 AM | 2,766 |
| Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 15,789 | 23,539 | 8,117 | 7,672 | 3,346 | 2,747 | 10,648 | 8:00 AM | 1,908 |
| 2 Av (![F](/src/mta_od_data/bullets/F.svg)) | Downtown | 15,709 | 19,949 | 4,124 | 11,585 | 0 | 0 | 61,851 | 6:00 PM | 1,605 |
| Nostrand Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 15,671 | 19,912 | 12,506 | 3,165 | 1,137 | 1,055 | 71,662 | 8:00 AM | 2,229 |
| 8 St-NYU (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 15,531 | 19,918 | 3,155 | 12,376 | 18 | 18 | 29,225 | 5:00 PM | 1,439 |
| 168 St-Washington Hts (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 15,515 | 20,100 | 6,875 | 8,640 | 9,127 | 9,127 | 28,541 | 4:00 PM | 1,484 |
| 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) | Downtown | 15,504 | 20,964 | 15,504 | 0 | 1 | 1 | 0 | 8:00 AM | 2,093 |
| 3 Av-149 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 15,397 | 23,315 | 3,348 | 12,049 | 83 | 83 | 53,105 | 5:00 PM | 1,645 |
| 4 Av-9 St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 15,356 | 18,605 | 4,734 | 10,623 | 9,433 | 9,433 | 32,106 | 5:00 PM | 1,694 |
| 145 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 15,343 | 21,266 | 6,208 | 9,135 | 6,022 | 5,255 | 42,388 | 5:00 PM | 1,674 |
| Canal St (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 15,326 | 20,459 | 13,692 | 1,634 | 6,808 | 6,808 | 7,895 | 5:00 PM | 1,557 |
| 90 St-Elmhurst Av (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 15,319 | 16,516 | 2,502 | 12,817 | 5 | 5 | 64,532 | 5:00 PM | 1,758 |
| Vernon Blvd-Jackson Av (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 15,229 | 16,409 | 3,464 | 11,766 | 7 | 7 | 79,319 | 5:00 PM | 2,199 |
| 2 Av (![F](/src/mta_od_data/bullets/F.svg)) | Uptown | 15,153 | 19,278 | 10,852 | 4,301 | 0 | 0 | 60,758 | 8:00 AM | 1,379 |
| Flatbush Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 15,125 | 20,950 | 15,125 | 0 | 0 | 0 | 0 | 8:00 AM | 2,115 |
| 86 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 15,046 | 19,743 | 10,775 | 4,271 | 17 | 17 | 51,838 | 8:00 AM | 1,866 |
| Utica Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 15,013 | 21,018 | 3,539 | 11,474 | 3,149 | 1,941 | 57,022 | 5:00 PM | 1,906 |
| 96 St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 15,002 | 18,672 | 11,605 | 3,397 | 27 | 27 | 42,830 | 8:00 AM | 1,682 |
| WTC Cortlandt (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 14,981 | 15,114 | 1,394 | 13,587 | 0 | 0 | 16,848 | 8:00 AM | 1,893 |
| 96 St (![6](/src/mta_od_data/bullets/6.svg)) | The Bronx | 14,974 | 18,638 | 3,366 | 11,608 | 27 | 27 | 46,481 | 8:00 AM | 1,631 |
| 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) | Last Stop | 14,970 | 20,250 | 0 | 14,970 | 1 | 1 | 0 | 5:00 PM | 1,514 |
| 8 St-NYU (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 14,899 | 19,197 | 11,672 | 3,227 | 18 | 18 | 24,931 | 5:00 PM | 1,628 |
| 86 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 14,861 | 19,473 | 4,095 | 10,767 | 17 | 17 | 58,259 | 5:00 PM | 1,490 |
| Brighton Beach (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 14,832 | 19,831 | 10,623 | 4,209 | 5,734 | 2,867 | 7,748 | 7:00 AM | 1,689 |
| Jamaica-179 St (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 14,825 | 22,265 | 14,825 | 0 | 5 | 5 | 0 | 7:00 AM | 2,423 |
| Prospect Park (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Southbound | 14,641 | 19,709 | 3,666 | 10,975 | 6,156 | 3,491 | 64,305 | 5:00 PM | 1,476 |
| Spring St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Downtown | 14,606 | 17,316 | 4,008 | 10,597 | 0 | 0 | 37,640 | 9:00 AM | 1,559 |
| Bergen St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 14,588 | 17,392 | 3,161 | 11,426 | 4,200 | 3,128 | 49,509 | 5:00 PM | 1,528 |
| 5 Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 14,500 | 19,107 | 7,373 | 7,127 | 280 | 280 | 59,079 | 5:00 PM | 1,501 |
| Wall St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Uptown | 14,348 | 21,733 | 12,300 | 2,049 | 0 | 0 | 67,053 | 5:00 PM | 1,951 |
| Flatbush Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Last Stop | 14,342 | 19,876 | 0 | 14,342 | 0 | 0 | 0 | 6:00 PM | 1,627 |
| 145 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Uptown | 14,333 | 20,210 | 7,142 | 7,191 | 5,419 | 4,890 | 37,137 | 4:00 PM | 1,777 |
| Prospect Park (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Northbound | 14,306 | 19,069 | 10,653 | 3,653 | 6,120 | 3,473 | 67,253 | 8:00 AM | 1,807 |
| Spring St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Uptown | 14,233 | 16,883 | 9,932 | 4,302 | 0 | 0 | 35,846 | 5:00 PM | 1,764 |
| Astor Pl (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 14,102 | 19,194 | 10,646 | 3,456 | 0 | 0 | 46,800 | 8:00 AM | 1,250 |
| 57 St (![M](/src/mta_od_data/bullets/M.svg)) | Uptown | 14,077 | 16,999 | 5,019 | 9,058 | 273 | 273 | 52,727 | 8:00 AM | 1,292 |
| Wall St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Downtown | 14,023 | 21,264 | 1,761 | 12,262 | 0 | 0 | 56,085 | 8:00 AM | 1,725 |
| South Ferry (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 13,984 | 20,481 | 13,984 | 0 | 2,332 | 2,332 | 0 | 5:00 PM | 1,773 |
| Jamaica-179 St (![F](/src/mta_od_data/bullets/F.svg)) | Last Stop | 13,961 | 20,980 | 0 | 13,961 | 5 | 5 | 0 | 5:00 PM | 2,130 |
| Canal St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Downtown | 13,902 | 18,718 | 3,545 | 10,357 | 8,601 | 8,601 | 15,192 | 8:00 AM | 1,462 |
| 4 Av-9 St (![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 13,808 | 16,810 | 6,846 | 6,961 | 8,767 | 8,767 | 32,724 | 4:00 PM | 1,442 |
| Borough Hall (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Outbound | 13,767 | 20,845 | 5,722 | 8,045 | 1,541 | 1,541 | 39,605 | 5:00 PM | 1,478 |
| 5 Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Queens | 13,759 | 18,130 | 6,392 | 7,366 | 280 | 280 | 47,284 | 5:00 PM | 1,334 |
| 57 St (![M](/src/mta_od_data/bullets/M.svg)) | Downtown | 13,650 | 16,451 | 8,417 | 5,233 | 273 | 273 | 52,493 | 5:00 PM | 1,454 |
| Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 13,529 | 20,281 | 6,264 | 7,265 | 1,507 | 1,489 | 12,093 | 5:00 PM | 1,716 |
| York St (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 13,469 | 14,905 | 9,241 | 4,228 | 0 | 0 | 47,892 | 5:00 PM | 1,462 |
| Astor Pl (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 13,423 | 18,184 | 2,850 | 10,573 | 0 | 0 | 42,059 | 5:00 PM | 1,301 |
| 46 St-Bliss St (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 13,421 | 15,368 | 9,074 | 4,348 | 668 | 668 | 79,531 | 8:00 AM | 1,740 |
| 116 St-Columbia (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 13,346 | 17,036 | 11,041 | 2,305 | 0 | 0 | 51,747 | 5:00 PM | 1,679 |
| 82 St-Jackson Hts (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 13,332 | 17,113 | 3,466 | 9,865 | 18 | 18 | 73,883 | 4:00 PM | 1,410 |
| 46 St-Bliss St (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 13,327 | 15,256 | 4,269 | 9,058 | 668 | 668 | 83,795 | 5:00 PM | 1,549 |
| Houston St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 13,308 | 17,299 | 2,477 | 10,831 | 12 | 12 | 27,155 | 8:00 AM | 1,897 |
| Nevins St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 13,141 | 17,884 | 7,273 | 5,869 | 4,982 | 2,629 | 92,586 | 8:00 AM | 2,273 |
| East Broadway (![F](/src/mta_od_data/bullets/F.svg)) | Brooklyn | 13,087 | 15,569 | 4,096 | 8,990 | 0 | 0 | 50,486 | 5:00 PM | 1,300 |
| 116 St-Columbia (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 13,070 | 16,679 | 2,113 | 10,957 | 0 | 0 | 53,163 | 9:00 AM | 1,291 |
| 111 St (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 13,016 | 13,403 | 10,504 | 2,512 | 0 | 0 | 44,628 | 7:00 AM | 1,845 |
| Houston St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 12,925 | 16,667 | 10,265 | 2,660 | 12 | 12 | 25,961 | 5:00 PM | 1,881 |
| 79 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 12,859 | 16,288 | 9,687 | 3,172 | 19 | 19 | 59,441 | 8:00 AM | 1,289 |
| South Ferry (![1](/src/mta_od_data/bullets/1.svg)) | Last Stop | 12,794 | 19,117 | 0 | 12,794 | 1,288 | 1,288 | 0 | 8:00 AM | 1,296 |
| 79 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 12,757 | 16,141 | 3,095 | 9,662 | 19 | 19 | 65,931 | 5:00 PM | 1,275 |
| East Broadway (![F](/src/mta_od_data/bullets/F.svg)) | Uptown | 12,725 | 15,133 | 8,566 | 4,159 | 0 | 0 | 52,974 | 8:00 AM | 1,152 |
| Church Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 12,719 | 20,848 | 10,695 | 2,024 | 970 | 574 | 56,587 | 8:00 AM | 1,831 |
| 82 St-Jackson Hts (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 12,639 | 16,293 | 9,500 | 3,139 | 18 | 18 | 90,511 | 8:00 AM | 1,194 |
| E 180 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 12,623 | 17,180 | 4,229 | 8,395 | 6,300 | 3,489 | 30,433 | 6:00 PM | 1,774 |
| Astoria-Ditmars Blvd (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Manhattan | 12,572 | 19,206 | 12,572 | 0 | 0 | 0 | 0 | 8:00 AM | 1,959 |
| Bergen St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Northbound | 12,357 | 14,595 | 10,357 | 2,000 | 2,055 | 2,055 | 53,364 | 8:00 AM | 1,532 |
| Astoria-Ditmars Blvd (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Last Stop | 12,349 | 18,875 | 0 | 12,349 | 0 | 0 | 0 | 6:00 PM | 1,629 |
| York St (![F](/src/mta_od_data/bullets/F.svg)) | Southbound | 12,332 | 13,565 | 3,445 | 8,886 | 0 | 0 | 45,696 | 5:00 PM | 1,234 |
| Prince St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 12,281 | 15,984 | 8,290 | 3,991 | 10 | 7 | 19,868 | 5:00 PM | 1,474 |
| Canal St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 12,189 | 16,281 | 1,541 | 10,648 | 4,054 | 4,045 | 5,238 | 5:00 PM | 1,068 |
| Parkchester (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 12,184 | 19,605 | 11,050 | 1,134 | 1,617 | 1,205 | 16,637 | 7:00 AM | 2,028 |
| 111 St (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 12,179 | 12,512 | 2,199 | 9,981 | 0 | 0 | 32,724 | 5:00 PM | 1,385 |
| Church Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 11,948 | 19,796 | 1,894 | 10,054 | 404 | 291 | 54,453 | 6:00 PM | 1,419 |
| Hunts Point Av (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 11,948 | 16,902 | 3,965 | 7,983 | 4,189 | 2,212 | 33,053 | 5:00 PM | 1,699 |
| Parkchester (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 11,943 | 19,186 | 1,107 | 10,835 | 1,691 | 1,242 | 15,462 | 4:00 PM | 1,506 |
| 125 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 11,888 | 16,483 | 3,943 | 7,945 | 143 | 143 | 38,191 | 5:00 PM | 1,199 |
| Newkirk Plaza (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 11,863 | 15,937 | 3,093 | 8,769 | 3,900 | 2,151 | 42,374 | 6:00 PM | 1,460 |
| 63 Dr-Rego Park (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 11,847 | 16,980 | 9,285 | 2,562 | 0 | 0 | 13,608 | 8:00 AM | 1,659 |
| Cortlandt St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 11,832 | 17,823 | 6,065 | 5,767 | 2,093 | 2,093 | 14,363 | 5:00 PM | 1,264 |
| 28 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 11,780 | 16,880 | 3,194 | 8,586 | 0 | 0 | 48,373 | 8:00 AM | 1,280 |
| 28 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 11,747 | 15,508 | 4,066 | 7,681 | 1 | 1 | 45,577 | 5:00 PM | 1,011 |
| Canarsie-Rockaway Pkwy (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 11,699 | 16,743 | 11,699 | 0 | 6 | 6 | 0 | 7:00 AM | 1,671 |
| Canal St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Brooklyn | 11,669 | 15,781 | 9,174 | 2,495 | 6,826 | 6,826 | 13,129 | 5:00 PM | 1,424 |
| 30 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Manhattan | 11,652 | 18,943 | 11,249 | 404 | 0 | 0 | 20,853 | 8:00 AM | 1,945 |
| 125 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 11,618 | 16,081 | 7,778 | 3,840 | 143 | 143 | 40,368 | 8:00 AM | 1,132 |
| Fulton St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Downtown | 11,603 | 16,214 | 1,269 | 10,334 | 6,321 | 6,321 | 4,253 | 8:00 AM | 1,344 |
| 81 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 11,572 | 14,476 | 1,657 | 9,915 | 0 | 0 | 35,639 | 11:00 AM | 927 |
| Prince St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 11,547 | 14,922 | 3,170 | 8,377 | 3 | 3 | 24,003 | 5:00 PM | 1,057 |
| Marcy Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Outbound | 11,512 | 16,476 | 6,089 | 5,422 | 622 | 572 | 44,566 | 5:00 PM | 1,151 |
| 81 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 11,503 | 14,416 | 9,820 | 1,684 | 0 | 0 | 35,435 | 5:00 PM | 1,798 |
| 28 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 11,455 | 16,319 | 8,218 | 3,237 | 0 | 0 | 45,704 | 5:00 PM | 1,327 |
| Myrtle-Wyckoff Avs (![M](/src/mta_od_data/bullets/M.svg)) | Inbound | 11,425 | 13,632 | 5,248 | 6,177 | 9,121 | 9,121 | 7,881 | 8:00 AM | 1,304 |
| 30 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Astoria | 11,391 | 18,525 | 437 | 10,954 | 0 | 0 | 20,346 | 5:00 PM | 1,456 |
| 23 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 11,372 | 16,163 | 7,689 | 3,683 | 0 | 0 | 41,252 | 5:00 PM | 1,209 |
| Carroll St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Northbound | 11,310 | 13,317 | 9,625 | 1,685 | 500 | 500 | 45,740 | 8:00 AM | 1,685 |
| Elmhurst Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 11,298 | 13,053 | 9,738 | 1,560 | 0 | 0 | 43,475 | 7:00 AM | 1,641 |
| Spring St (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 11,205 | 13,182 | 9,227 | 1,979 | 0 | 0 | 19,608 | 5:00 PM | 1,162 |
| 23 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 11,176 | 16,017 | 3,318 | 7,858 | 0 | 0 | 43,709 | 8:00 AM | 1,078 |
| Elmhurst Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 11,155 | 12,899 | 1,562 | 9,593 | 0 | 0 | 47,490 | 6:00 PM | 1,285 |
| 116 St (![6](/src/mta_od_data/bullets/6.svg)) | The Bronx | 11,145 | 15,488 | 4,407 | 6,738 | 137 | 137 | 35,752 | 5:00 PM | 1,098 |
| Newkirk Plaza (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 11,137 | 15,101 | 8,605 | 2,532 | 2,843 | 1,623 | 44,459 | 8:00 AM | 1,786 |
| DeKalb Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 11,136 | 12,123 | 8,998 | 2,138 | 0 | 0 | 48,773 | 8:00 AM | 1,570 |
| Fulton St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Brooklyn | 11,110 | 15,519 | 9,929 | 1,181 | 6,429 | 6,429 | 3,993 | 5:00 PM | 1,281 |
| Carroll St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 11,100 | 13,064 | 1,678 | 9,422 | 500 | 500 | 43,248 | 6:00 PM | 1,313 |
| 63 Dr-Rego Park (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 11,061 | 15,870 | 2,257 | 8,804 | 0 | 0 | 17,963 | 5:00 PM | 1,474 |
| 28 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 10,963 | 14,485 | 6,961 | 4,002 | 1 | 1 | 42,362 | 5:00 PM | 1,273 |
| Marcy Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 10,891 | 15,602 | 5,169 | 5,722 | 550 | 536 | 41,082 | 8:00 AM | 1,214 |
| Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 10,883 | 15,279 | 1,934 | 8,949 | 987 | 512 | 16,401 | 5:00 PM | 1,539 |
| Cortlandt St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 10,869 | 16,274 | 5,315 | 5,554 | 1,744 | 1,744 | 15,257 | 5:00 PM | 1,280 |
| Spring St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 10,826 | 12,668 | 1,458 | 9,368 | 0 | 0 | 14,428 | 5:00 PM | 890 |
| 103 St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 10,784 | 14,395 | 7,285 | 3,499 | 52 | 52 | 38,942 | 8:00 AM | 1,387 |
| Canal St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 10,758 | 15,068 | 5,123 | 5,636 | 5,324 | 5,302 | 16,074 | 5:00 PM | 1,130 |
| Christopher St-Stonewall (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 10,721 | 11,638 | 1,996 | 8,726 | 0 | 0 | 35,991 | 6:00 PM | 1,018 |
| 7 Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 10,712 | 13,147 | 1,225 | 9,487 | 291 | 155 | 28,239 | 5:00 PM | 1,296 |
| 7 Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Northbound | 10,643 | 13,078 | 9,328 | 1,315 | 246 | 133 | 30,321 | 8:00 AM | 1,599 |
| Myrtle-Wyckoff Avs (![M](/src/mta_od_data/bullets/M.svg)) | Middle Village | 10,632 | 12,518 | 5,605 | 5,026 | 8,152 | 8,152 | 7,648 | 5:00 PM | 1,240 |
| 116 St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 10,537 | 14,611 | 6,616 | 3,920 | 137 | 137 | 31,678 | 8:00 AM | 1,383 |
| Steinway St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 10,533 | 16,160 | 3,522 | 7,011 | 48 | 48 | 41,202 | 5:00 PM | 1,232 |
| Canarsie-Rockaway Pkwy (![L](/src/mta_od_data/bullets/L.svg)) | Last Stop | 10,517 | 15,059 | 0 | 10,517 | 6 | 6 | 0 | 5:00 PM | 1,233 |
| DeKalb Av (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 10,465 | 11,408 | 1,841 | 8,625 | 0 | 0 | 45,701 | 6:00 PM | 1,201 |
| Christopher St-Stonewall (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 10,409 | 11,213 | 8,312 | 2,097 | 0 | 0 | 34,128 | 5:00 PM | 936 |
| Broadway (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Manhattan | 10,366 | 10,907 | 9,878 | 488 | 0 | 0 | 31,614 | 8:00 AM | 1,786 |
| Broadway (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Astoria | 10,338 | 10,896 | 515 | 9,822 | 0 | 0 | 30,784 | 5:00 PM | 1,347 |
| Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 10,337 | 14,587 | 8,906 | 1,430 | 44 | 41 | 16,940 | 8:00 AM | 1,555 |
| 21 St-Queensbridge (![M](/src/mta_od_data/bullets/M.svg)) | Manhattan | 10,322 | 12,691 | 7,073 | 3,249 | 21 | 20 | 60,670 | 8:00 AM | 1,248 |
| 110 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 10,314 | 12,548 | 8,536 | 1,778 | 0 | 0 | 61,010 | 8:00 AM | 997 |
| World Trade Center (![E](/src/mta_od_data/bullets/E.svg)) | Uptown | 10,306 | 15,060 | 10,306 | 0 | 3,026 | 3,026 | 0 | 5:00 PM | 1,571 |
| 110 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 10,284 | 12,514 | 1,821 | 8,463 | 0 | 0 | 62,299 | 5:00 PM | 950 |
| 103 St (![6](/src/mta_od_data/bullets/6.svg)) | The Bronx | 10,226 | 13,651 | 3,368 | 6,858 | 52 | 52 | 42,989 | 4:00 PM | 952 |
| Hunts Point Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 10,153 | 14,212 | 7,343 | 2,810 | 2,410 | 1,322 | 36,141 | 7:00 AM | 1,766 |
| 86 St (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 10,151 | 12,356 | 10,146 | 4 | 0 | 0 | 4,541 | 8:00 AM | 1,249 |
| Church Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Northbound | 10,101 | 13,059 | 8,013 | 2,088 | 2,514 | 1,272 | 15,021 | 7:00 AM | 1,440 |
| 103 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 10,079 | 12,741 | 8,452 | 1,627 | 0 | 0 | 67,919 | 8:00 AM | 1,244 |
| 103 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 10,016 | 12,651 | 1,641 | 8,375 | 0 | 0 | 69,121 | 5:00 PM | 997 |
| Church Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Flatbush | 10,007 | 13,292 | 1,767 | 8,240 | 2,725 | 1,363 | 20,878 | 5:00 PM | 1,997 |
| 21 St-Queensbridge (![M](/src/mta_od_data/bullets/M.svg)) | Outbound | 10,002 | 12,380 | 3,167 | 6,835 | 20 | 20 | 63,751 | 5:00 PM | 1,050 |
| Steinway St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 9,999 | 15,345 | 6,676 | 3,323 | 48 | 48 | 34,895 | 8:00 AM | 1,407 |
| 86 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 9,913 | 11,621 | 2,125 | 7,787 | 0 | 0 | 29,509 | 6:00 PM | 943 |
| High St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 9,892 | 12,628 | 7,146 | 2,746 | 2 | 2 | 84,770 | 8:00 AM | 1,111 |
| 135 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 9,862 | 15,518 | 6,965 | 2,897 | 706 | 518 | 37,242 | 8:00 AM | 1,209 |
| 137 St-City College (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 9,802 | 13,624 | 7,909 | 1,893 | 0 | 0 | 41,611 | 8:00 AM | 1,134 |
| 137 St-City College (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 9,785 | 13,593 | 1,903 | 7,881 | 0 | 0 | 42,795 | 6:00 PM | 863 |
| 8 Av (![N](/src/mta_od_data/bullets/N.svg)) | Manhattan | 9,761 | 12,084 | 6,593 | 3,168 | 0 | 0 | 24,634 | 8:00 AM | 1,115 |
| 86 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 9,653 | 11,340 | 7,659 | 1,994 | 0 | 0 | 29,459 | 8:00 AM | 1,118 |
| 8 Av (![N](/src/mta_od_data/bullets/N.svg)) | Coney Island | 9,636 | 11,989 | 3,233 | 6,402 | 0 | 0 | 24,419 | 5:00 PM | 1,025 |
| Greenpoint Av (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 9,635 | 10,790 | 4,761 | 4,874 | 0 | 0 | 25,372 | 5:00 PM | 1,086 |
| Euclid Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 9,612 | 13,700 | 8,423 | 1,189 | 1,947 | 1,218 | 33,354 | 7:00 AM | 1,379 |
| High St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 9,577 | 12,273 | 2,453 | 7,124 | 2 | 2 | 83,281 | 5:00 PM | 1,079 |
| 86 St (![R](/src/mta_od_data/bullets/R.svg)) | Bay Ridge | 9,531 | 11,608 | 4 | 9,527 | 0 | 0 | 4,254 | 5:00 PM | 1,383 |
| Greenpoint Av (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 9,516 | 10,618 | 4,761 | 4,755 | 0 | 0 | 24,904 | 6:00 PM | 906 |
| 135 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 9,454 | 14,908 | 2,697 | 6,757 | 330 | 330 | 35,377 | 5:00 PM | 938 |
| Mets-Willets Point (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 9,373 | 7,583 | 8,163 | 1,210 | 1,167 | 788 | 49,284 | 10:00 PM | 1,249 |
| 72 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 9,297 | 9,689 | 1,353 | 7,944 | 3 | 3 | 44,201 | 5:00 PM | 789 |
| World Trade Center (![E](/src/mta_od_data/bullets/E.svg)) | Last Stop | 9,250 | 13,571 | 0 | 9,250 | 1,956 | 1,956 | 0 | 8:00 AM | 1,351 |
| 40 St-Lowery St (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 9,154 | 11,214 | 6,126 | 3,028 | 196 | 196 | 85,577 | 8:00 AM | 1,472 |
| 40 St-Lowery St (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 9,110 | 11,164 | 2,964 | 6,146 | 196 | 196 | 89,890 | 5:00 PM | 1,096 |
| 72 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 9,092 | 9,494 | 7,773 | 1,319 | 3 | 3 | 43,936 | 4:00 PM | 1,008 |
| Borough Hall (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 9,073 | 13,473 | 6,318 | 2,755 | 2,470 | 2,470 | 38,033 | 8:00 AM | 1,308 |
| Astoria Blvd (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Manhattan | 8,989 | 2,546 | 8,836 | 152 | 0 | 0 | 12,420 | 8:00 AM | 1,576 |
| Euclid Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Queens | 8,965 | 12,813 | 1,040 | 7,925 | 1,689 | 1,089 | 30,713 | 5:00 PM | 940 |
| Brighton Beach (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 8,962 | 12,511 | 1,486 | 7,476 | 203 | 101 | 10,859 | 5:00 PM | 912 |
| 33 St-Rawson St (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 8,941 | 11,471 | 4,202 | 4,739 | 9 | 9 | 86,964 | 7:00 AM | 1,109 |
| 33 St-Rawson St (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 8,900 | 11,426 | 4,512 | 4,388 | 9 | 9 | 91,524 | 2:00 PM | 963 |
| Nassau Av (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 8,878 | 10,572 | 4,158 | 4,719 | 0 | 0 | 25,500 | 8:00 AM | 916 |
| Nassau Av (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 8,850 | 10,621 | 4,607 | 4,244 | 0 | 0 | 25,889 | 5:00 PM | 999 |
| Astoria Blvd (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Astoria | 8,758 | 2,483 | 162 | 8,596 | 0 | 0 | 12,187 | 5:00 PM | 1,174 |
| 175 St (![A](/src/mta_od_data/bullets/A.svg)) | Downtown | 8,655 | 14,428 | 8,281 | 374 | 0 | 0 | 22,275 | 8:00 AM | 1,030 |
| Borough Hall (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Outbound | 8,652 | 12,911 | 3,619 | 5,034 | 1,622 | 1,622 | 34,863 | 5:00 PM | 1,002 |
| 96 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 8,591 | 11,098 | 2,277 | 6,313 | 0 | 0 | 25,321 | 5:00 PM | 853 |
| 110 St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 8,489 | 11,015 | 6,318 | 2,171 | 2 | 2 | 36,123 | 8:00 AM | 1,110 |
| 53 St (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 8,441 | 10,403 | 6,486 | 1,956 | 173 | 173 | 24,194 | 7:00 AM | 967 |
| Graham Av (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 8,441 | 10,082 | 1,221 | 7,220 | 0 | 0 | 70,860 | 6:00 PM | 1,041 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 8,381 | 11,163 | 1,798 | 6,583 | 0 | 0 | 69,315 | 5:00 PM | 1,112 |
| Graham Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 8,353 | 9,976 | 7,185 | 1,168 | 0 | 0 | 73,442 | 8:00 AM | 1,290 |
| Jefferson St (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 8,258 | 7,810 | 1,492 | 6,766 | 0 | 0 | 52,833 | 6:00 PM | 898 |
| Canal St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 8,257 | 11,285 | 3,501 | 4,756 | 2,820 | 2,808 | 18,647 | 5:00 PM | 827 |
| Church Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 8,245 | 10,892 | 7,574 | 671 | 602 | 301 | 23,410 | 7:00 AM | 1,419 |
| 96 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 8,230 | 10,645 | 6,109 | 2,121 | 0 | 0 | 25,345 | 8:00 AM | 970 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 8,209 | 10,916 | 6,456 | 1,753 | 0 | 0 | 72,687 | 8:00 AM | 1,326 |
| Jefferson St (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 8,208 | 7,743 | 6,602 | 1,606 | 0 | 0 | 56,165 | 8:00 AM | 868 |
| 157 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 8,119 | 12,736 | 5,931 | 2,188 | 0 | 0 | 33,722 | 8:00 AM | 915 |
| 175 St (![A](/src/mta_od_data/bullets/A.svg)) | Uptown | 8,119 | 13,524 | 334 | 7,785 | 0 | 0 | 21,592 | 5:00 PM | 1,041 |
| 157 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 8,086 | 12,673 | 2,208 | 5,878 | 0 | 0 | 34,973 | 5:00 PM | 809 |
| 181 St (![A](/src/mta_od_data/bullets/A.svg)) | Downtown | 8,050 | 11,461 | 7,682 | 369 | 0 | 0 | 14,968 | 8:00 AM | 1,195 |
| 110 St (![6](/src/mta_od_data/bullets/6.svg)) | The Bronx | 8,028 | 10,418 | 2,080 | 5,948 | 2 | 2 | 40,410 | 5:00 PM | 849 |
| 181 St (![1](/src/mta_od_data/bullets/1.svg)) | The Bronx | 8,018 | 11,527 | 1,847 | 6,170 | 0 | 0 | 29,246 | 5:00 PM | 838 |
| 181 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 7,996 | 11,467 | 6,401 | 1,595 | 0 | 0 | 30,524 | 7:00 AM | 859 |
| Roosevelt Island (![M](/src/mta_od_data/bullets/M.svg)) | Downtown | 7,911 | 8,536 | 6,795 | 1,116 | 198 | 198 | 66,627 | 8:00 AM | 1,060 |
| Roosevelt Island (![M](/src/mta_od_data/bullets/M.svg)) | Queens | 7,806 | 8,452 | 1,064 | 6,742 | 198 | 198 | 69,522 | 5:00 PM | 904 |
| 181 St (![A](/src/mta_od_data/bullets/A.svg)) | Uptown | 7,791 | 11,082 | 319 | 7,473 | 0 | 0 | 14,453 | 6:00 PM | 982 |
| 116 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 7,776 | 11,437 | 5,744 | 2,032 | 62 | 62 | 46,114 | 8:00 AM | 944 |
| 116 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 7,737 | 11,405 | 2,056 | 5,681 | 62 | 62 | 44,079 | 5:00 PM | 814 |
| 125 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 7,621 | 8,455 | 6,076 | 1,545 | 0 | 0 | 47,975 | 5:00 PM | 849 |
| 125 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 7,588 | 8,405 | 1,494 | 6,094 | 0 | 0 | 49,182 | 5:00 PM | 687 |
| Flushing Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Manhattan | 7,569 | 9,646 | 3,641 | 3,929 | 325 | 163 | 25,537 | 5:00 PM | 1,088 |
| Flushing Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Outbound | 7,538 | 9,613 | 4,013 | 3,525 | 209 | 105 | 28,828 | 8:00 AM | 1,126 |
| Bedford-Nostrand Avs (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 7,502 | 9,507 | 4,157 | 3,344 | 0 | 0 | 24,333 | 8:00 AM | 769 |
| Church Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 7,409 | 9,766 | 785 | 6,624 | 37 | 33 | 14,172 | 5:00 PM | 878 |
| Fordham Rd (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 7,405 | 10,572 | 6,915 | 490 | 0 | 0 | 20,269 | 7:00 AM | 865 |
| 45 St (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 7,327 | 8,791 | 6,152 | 1,175 | 55 | 55 | 29,505 | 7:00 AM | 928 |
| Halsey St (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 7,272 | 7,927 | 5,748 | 1,524 | 0 | 0 | 29,945 | 8:00 AM | 927 |
| Union St (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 7,203 | 8,246 | 5,565 | 1,638 | 3 | 3 | 40,042 | 8:00 AM | 1,019 |
| Tremont Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 7,162 | 11,646 | 6,457 | 706 | 975 | 690 | 22,818 | 8:00 AM | 1,292 |
| Livonia Av (![L](/src/mta_od_data/bullets/L.svg)) | Canarsie | 7,147 | 9,523 | 1,419 | 5,728 | 4,966 | 4,966 | 13,663 | 5:00 PM | 704 |
| Fordham Rd (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 7,134 | 10,210 | 563 | 6,571 | 0 | 0 | 19,458 | 5:00 PM | 788 |
| 145 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 7,128 | 9,749 | 1,641 | 5,488 | 0 | 0 | 39,211 | 5:00 PM | 688 |
| 53 St (![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 7,128 | 8,774 | 1,454 | 5,674 | 173 | 173 | 24,920 | 5:00 PM | 747 |
| 231 St (![1](/src/mta_od_data/bullets/1.svg)) | Manhattan | 7,089 | 10,333 | 6,969 | 119 | 0 | 0 | 8,283 | 7:00 AM | 998 |
| 145 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 7,052 | 9,662 | 5,452 | 1,600 | 0 | 0 | 38,052 | 8:00 AM | 720 |
| Fordham Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 7,027 | 12,912 | 6,855 | 172 | 214 | 214 | 13,830 | 7:00 AM | 854 |
| Franklin Av (![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 7,011 | 9,747 | 3,301 | 3,710 | 3,433 | 3,433 | 22,325 | 8:00 AM | 801 |
| 231 St (![1](/src/mta_od_data/bullets/1.svg)) | Van Cortlandt | 7,009 | 10,221 | 116 | 6,893 | 0 | 0 | 8,051 | 5:00 PM | 805 |
| Burnside Av (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 6,989 | 10,578 | 6,234 | 755 | 32 | 32 | 29,884 | 7:00 AM | 803 |
| 167 St (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 6,985 | 9,116 | 5,988 | 998 | 0 | 0 | 44,770 | 7:00 AM | 911 |
| Union St (![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 6,954 | 7,968 | 1,548 | 5,406 | 3 | 3 | 38,137 | 6:00 PM | 840 |
| Halsey St (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 6,947 | 7,572 | 1,444 | 5,503 | 0 | 0 | 27,584 | 5:00 PM | 814 |
| Court St (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 6,946 | 10,118 | 2,131 | 4,816 | 2,396 | 2,396 | 16,190 | 8:00 AM | 838 |
| 46 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 6,935 | 9,528 | 5,243 | 1,692 | 9 | 9 | 32,974 | 8:00 AM | 1,083 |
| Chambers St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Downtown | 6,931 | 9,755 | 1,391 | 5,540 | 3,859 | 3,859 | 13,197 | 8:00 AM | 933 |
| Inwood-207 St (![A](/src/mta_od_data/bullets/A.svg)) | Downtown | 6,926 | 10,213 | 6,926 | 0 | 0 | 0 | 0 | 8:00 AM | 968 |
| 3 Av (![L](/src/mta_od_data/bullets/L.svg)) | Brooklyn | 6,918 | 7,213 | 3,485 | 3,433 | 0 | 0 | 107,279 | 6:00 PM | 738 |
| Burnside Av (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 6,886 | 10,399 | 1,003 | 5,883 | 475 | 254 | 28,266 | 4:00 PM | 676 |
| Kingsbridge Rd (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 6,884 | 9,583 | 6,484 | 400 | 0 | 0 | 14,275 | 7:00 AM | 958 |
| Bedford-Nostrand Avs (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 6,877 | 8,750 | 3,164 | 3,713 | 0 | 0 | 23,762 | 5:00 PM | 655 |
| Morgan Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 6,871 | 7,643 | 5,736 | 1,135 | 0 | 0 | 61,632 | 8:00 AM | 740 |
| Morgan Av (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 6,863 | 7,643 | 1,000 | 5,864 | 0 | 0 | 58,599 | 6:00 PM | 740 |
| Briarwood (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 6,852 | 8,697 | 5,109 | 1,743 | 2,556 | 1,434 | 36,177 | 5:00 AM | 786 |
| 46 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 6,843 | 9,410 | 1,638 | 5,205 | 9 | 9 | 39,519 | 5:00 PM | 816 |
| Fulton St (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 6,835 | 7,139 | 3,365 | 3,470 | 0 | 0 | 25,084 | 5:00 PM | 603 |
| Fordham Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Northbound | 6,829 | 12,566 | 193 | 6,636 | 224 | 219 | 13,535 | 5:00 PM | 816 |
| Clinton-Washington Avs (![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 6,783 | 7,957 | 5,328 | 1,455 | 0 | 0 | 24,171 | 8:00 AM | 1,225 |
| 167 St (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 6,778 | 8,869 | 1,071 | 5,707 | 93 | 47 | 41,948 | 4:00 PM | 744 |
| 45 St (![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 6,719 | 8,070 | 1,072 | 5,647 | 55 | 55 | 29,522 | 5:00 PM | 762 |
| 18 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 6,714 | 9,907 | 4,354 | 2,361 | 0 | 0 | 40,581 | 5:00 PM | 753 |
| 67 Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 6,704 | 9,475 | 2,295 | 4,409 | 0 | 0 | 15,812 | 5:00 PM | 716 |
| Tremont Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Northbound | 6,693 | 11,000 | 658 | 6,034 | 875 | 639 | 22,129 | 5:00 PM | 1,136 |
| 3 Av-138 St (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 6,679 | 9,031 | 5,345 | 1,335 | 185 | 112 | 51,282 | 8:00 AM | 987 |
| 67 Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 6,650 | 9,370 | 4,531 | 2,119 | 0 | 0 | 11,639 | 7:00 AM | 847 |
| Bay Ridge Av (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 6,608 | 8,243 | 6,138 | 470 | 0 | 0 | 18,818 | 8:00 AM | 924 |
| Rector St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 6,605 | 9,605 | 6,046 | 560 | 0 | 0 | 13,425 | 5:00 PM | 761 |
| 18 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 6,576 | 9,810 | 2,120 | 4,456 | 0 | 0 | 42,570 | 8:00 AM | 741 |
| Inwood-207 St (![A](/src/mta_od_data/bullets/A.svg)) | Last Stop | 6,574 | 9,699 | 0 | 6,574 | 0 | 0 | 0 | 5:00 PM | 736 |
| 110 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 6,563 | 8,062 | 4,939 | 1,624 | 0 | 0 | 20,299 | 8:00 AM | 785 |
| Court St (![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 6,532 | 9,621 | 3,871 | 2,662 | 2,435 | 2,435 | 15,695 | 5:00 PM | 806 |
| Winthrop St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 6,526 | 6,947 | 6,220 | 306 | 0 | 0 | 30,678 | 8:00 AM | 794 |
| Kingsbridge Rd (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 6,502 | 9,064 | 425 | 6,078 | 0 | 0 | 13,943 | 5:00 PM | 648 |
| Livonia Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 6,471 | 8,631 | 5,119 | 1,352 | 3,720 | 3,720 | 15,155 | 8:00 AM | 706 |
| Franklin Av (![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 6,421 | 8,872 | 3,187 | 3,234 | 3,248 | 3,248 | 20,849 | 6:00 PM | 600 |
| 191 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 6,396 | 8,532 | 5,157 | 1,239 | 0 | 0 | 26,962 | 7:00 AM | 802 |
| Winthrop St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Flatbush | 6,389 | 6,804 | 329 | 6,060 | 0 | 0 | 28,789 | 6:00 PM | 632 |
| Clinton-Washington Avs (![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 6,372 | 7,472 | 1,300 | 5,072 | 0 | 0 | 22,783 | 6:00 PM | 804 |
| Hoyt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Outbound | 6,323 | 8,157 | 3,391 | 2,932 | 0 | 0 | 35,550 | 5:00 PM | 736 |
| 3 Av-138 St (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 6,315 | 8,542 | 1,298 | 5,017 | 38 | 38 | 48,238 | 5:00 PM | 668 |
| Bay Ridge Av (![R](/src/mta_od_data/bullets/R.svg)) | Bay Ridge | 6,303 | 7,867 | 448 | 5,854 | 0 | 0 | 17,669 | 6:00 PM | 713 |
| 169 St (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 6,287 | 8,384 | 6,198 | 89 | 0 | 0 | 13,715 | 7:00 AM | 749 |
| Rockaway Blvd (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 6,274 | 8,701 | 5,329 | 945 | 644 | 372 | 21,060 | 7:00 AM | 841 |
| Junius St (![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 6,264 | 8,148 | 4,628 | 1,636 | 4,161 | 4,161 | 7,658 | 7:00 AM | 622 |
| Junius St (![3](/src/mta_od_data/bullets/3.svg)) | New Lots | 6,183 | 8,150 | 1,802 | 4,381 | 4,525 | 4,525 | 6,954 | 4:00 PM | 593 |
| 110 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 6,168 | 7,573 | 1,495 | 4,673 | 0 | 0 | 20,743 | 5:00 PM | 643 |
| 167 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 6,134 | 9,384 | 5,481 | 653 | 0 | 0 | 26,151 | 7:00 AM | 697 |
| Grand Army Plaza (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Outbound | 6,088 | 7,983 | 1,368 | 4,720 | 66 | 66 | 35,338 | 6:00 PM | 832 |
| Rector St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 6,067 | 8,851 | 310 | 5,758 | 0 | 0 | 12,484 | 8:00 AM | 620 |
| Bay Pkwy (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 6,029 | 8,290 | 5,351 | 678 | 6 | 6 | 6,712 | 7:00 AM | 831 |
| 110 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 6,020 | 9,260 | 4,563 | 1,457 | 20 | 20 | 50,401 | 8:00 AM | 778 |
| 169 St (![F](/src/mta_od_data/bullets/F.svg)) | Jamaica | 5,995 | 7,998 | 95 | 5,900 | 0 | 0 | 13,321 | 5:00 PM | 712 |
| 167 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Northbound | 5,987 | 9,165 | 629 | 5,358 | 0 | 0 | 26,509 | 6:00 PM | 594 |
| Kingston-Throop Avs (![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 5,967 | 7,568 | 4,691 | 1,276 | 0 | 0 | 17,749 | 8:00 AM | 782 |
| Montrose Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 5,952 | 7,055 | 4,876 | 1,076 | 0 | 0 | 66,293 | 8:00 AM | 867 |
| Gates Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 5,945 | 7,914 | 4,289 | 1,656 | 26 | 26 | 16,799 | 8:00 AM | 812 |
| Montrose Av (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 5,942 | 7,031 | 987 | 4,955 | 0 | 0 | 63,476 | 6:00 PM | 690 |
| Grand Army Plaza (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 5,941 | 7,807 | 4,578 | 1,363 | 66 | 66 | 32,679 | 8:00 AM | 1,004 |
| Parsons Blvd (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 5,932 | 7,320 | 5,552 | 380 | 246 | 124 | 20,553 | 7:00 AM | 939 |
| Chambers St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Brooklyn | 5,893 | 8,321 | 3,798 | 2,095 | 2,794 | 2,794 | 11,827 | 5:00 PM | 663 |
| 110 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 5,878 | 9,038 | 1,315 | 4,562 | 20 | 20 | 48,445 | 5:00 PM | 593 |
| Bay Pkwy (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 5,877 | 8,082 | 654 | 5,223 | 13 | 9 | 6,538 | 6:00 PM | 693 |
| Hoyt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 5,877 | 7,629 | 2,578 | 3,299 | 0 | 0 | 38,210 | 8:00 AM | 629 |
| Newkirk Av-Little Haiti (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 5,875 | 7,698 | 5,685 | 190 | 0 | 0 | 14,934 | 7:00 AM | 884 |
| Parsons Blvd (![F](/src/mta_od_data/bullets/F.svg)) | Jamaica | 5,847 | 7,287 | 517 | 5,330 | 459 | 231 | 19,249 | 5:00 PM | 680 |
| Rockaway Blvd (![A](/src/mta_od_data/bullets/A.svg)) | Outbound | 5,825 | 8,056 | 691 | 5,134 | 100 | 100 | 18,696 | 5:00 PM | 729 |
| Grand St (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 5,824 | 6,907 | 1,086 | 4,737 | 0 | 0 | 67,344 | 5:00 PM | 603 |
| Simpson St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 5,801 | 8,333 | 1,282 | 4,519 | 0 | 0 | 34,769 | 5:00 PM | 599 |
| Northern Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 5,796 | 7,106 | 3,828 | 1,969 | 3 | 3 | 30,838 | 8:00 AM | 806 |
| 36 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Manhattan | 5,763 | 7,220 | 5,216 | 547 | 0 | 0 | 40,944 | 8:00 AM | 744 |
| 170 St (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 5,754 | 8,430 | 4,781 | 973 | 0 | 0 | 40,987 | 7:00 AM | 773 |
| Simpson St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 5,745 | 8,226 | 4,585 | 1,160 | 0 | 0 | 37,466 | 7:00 AM | 639 |
| Bay Pkwy (![N](/src/mta_od_data/bullets/N.svg)) | Manhattan | 5,724 | 7,028 | 5,003 | 721 | 0 | 0 | 11,735 | 8:00 AM | 817 |
| Halsey St (![J](/src/mta_od_data/bullets/J.svg)) | Manhattan | 5,711 | 7,788 | 3,761 | 1,950 | 37 | 37 | 15,038 | 8:00 AM | 745 |
| 36 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Astoria | 5,695 | 7,171 | 485 | 5,211 | 0 | 0 | 40,122 | 5:00 PM | 618 |
| 52 St (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 5,689 | 8,331 | 2,892 | 2,797 | 0 | 0 | 85,268 | 8:00 AM | 558 |
| Clark St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Outbound | 5,683 | 6,214 | 1,814 | 3,869 | 0 | 0 | 38,082 | 5:00 PM | 660 |
| 191 St (![1](/src/mta_od_data/bullets/1.svg)) | The Bronx | 5,676 | 7,611 | 988 | 4,688 | 0 | 0 | 26,405 | 5:00 PM | 591 |
| 3 Av (![L](/src/mta_od_data/bullets/L.svg)) | West Side | 5,623 | 5,823 | 2,502 | 3,121 | 0 | 0 | 108,973 | 8:00 AM | 488 |
| Avenue U (![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 5,616 | 7,639 | 4,678 | 939 | 0 | 0 | 12,925 | 8:00 AM | 783 |
| Mosholu Pkwy (![4](/src/mta_od_data/bullets/4.svg)) | Woodlawn | 5,612 | 8,959 | 59 | 5,553 | 0 | 0 | 4,925 | 4:00 PM | 540 |
| Dyckman St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 5,607 | 7,013 | 4,870 | 737 | 0 | 0 | 23,331 | 8:00 AM | 654 |
| Mosholu Pkwy (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 5,607 | 8,947 | 5,546 | 61 | 0 | 0 | 5,123 | 7:00 AM | 690 |
| Grand St (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 5,606 | 6,656 | 4,524 | 1,082 | 0 | 0 | 70,086 | 8:00 AM | 648 |
| 170 St (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 5,576 | 8,176 | 965 | 4,611 | 0 | 0 | 38,020 | 4:00 PM | 610 |
| Bay Pkwy (![N](/src/mta_od_data/bullets/N.svg)) | Coney Island | 5,563 | 6,831 | 680 | 4,883 | 0 | 0 | 11,801 | 6:00 PM | 686 |
| Gates Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Outbound | 5,559 | 7,422 | 1,609 | 3,950 | 26 | 26 | 16,345 | 6:00 PM | 678 |
| Broad St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Last Stop | 5,522 | 8,810 | 0 | 5,522 | 0 | 0 | 0 | 8:00 AM | 964 |
| Fort Hamilton Pkwy (![N](/src/mta_od_data/bullets/N.svg)) | Manhattan | 5,515 | 4,635 | 4,375 | 1,140 | 0 | 0 | 23,428 | 8:00 AM | 799 |
| Franklin St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 5,473 | 6,027 | 1,367 | 4,106 | 2 | 2 | 22,733 | 8:00 AM | 673 |
| Franklin St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 5,473 | 5,958 | 3,981 | 1,492 | 2 | 2 | 22,142 | 5:00 PM | 646 |
| Northern Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 5,467 | 6,719 | 1,812 | 3,656 | 3 | 3 | 37,501 | 5:00 PM | 643 |
| Newkirk Av-Little Haiti (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Flatbush | 5,409 | 7,089 | 161 | 5,248 | 0 | 0 | 14,181 | 6:00 PM | 665 |
| Fort Hamilton Pkwy (![N](/src/mta_od_data/bullets/N.svg)) | Coney Island | 5,366 | 4,518 | 1,160 | 4,206 | 0 | 0 | 23,446 | 6:00 PM | 620 |
| Avenue U (![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 5,363 | 7,309 | 899 | 4,464 | 0 | 0 | 17,765 | 5:00 PM | 641 |
| Pelham Pkwy (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 5,355 | 8,711 | 1,034 | 4,321 | 0 | 0 | 17,070 | 5:00 PM | 635 |
| Clinton-Washington Avs (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 5,337 | 5,933 | 2,345 | 2,993 | 0 | 0 | 25,457 | 5:00 PM | 549 |
| 116 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 5,305 | 7,656 | 3,437 | 1,867 | 6 | 6 | 18,486 | 8:00 AM | 587 |
| 79 St (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 5,302 | 6,667 | 4,620 | 682 | 0 | 0 | 18,699 | 7:00 AM | 879 |
| Dyckman St (![A](/src/mta_od_data/bullets/A.svg)) | Downtown | 5,284 | 7,418 | 5,282 | 2 | 4 | 2 | 6,924 | 8:00 AM | 700 |
| Pelham Pkwy (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 5,249 | 8,483 | 4,324 | 925 | 0 | 0 | 18,631 | 7:00 AM | 665 |
| 116 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 5,232 | 7,544 | 1,915 | 3,317 | 6 | 6 | 18,921 | 5:00 PM | 535 |
| Kingston-Throop Avs (![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 5,232 | 6,645 | 1,010 | 4,222 | 0 | 0 | 16,044 | 6:00 PM | 589 |
| Prospect Av (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 5,214 | 6,501 | 4,188 | 1,026 | 22 | 22 | 38,732 | 8:00 AM | 769 |
| Woodlawn (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 5,184 | 7,249 | 5,184 | 0 | 0 | 0 | 0 | 7:00 AM | 733 |
| Morrison Av-Soundview (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 5,175 | 7,368 | 4,483 | 692 | 0 | 0 | 15,243 | 7:00 AM | 833 |
| Broad St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Brooklyn | 5,174 | 8,251 | 5,174 | 0 | 0 | 0 | 0 | 5:00 PM | 960 |
| Elder Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 5,173 | 7,172 | 4,640 | 533 | 0 | 0 | 19,192 | 7:00 AM | 754 |
| Dyckman St (![1](/src/mta_od_data/bullets/1.svg)) | The Bronx | 5,166 | 6,483 | 754 | 4,413 | 0 | 0 | 22,980 | 4:00 PM | 570 |
| Ozone Park-Lefferts Blvd (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 5,155 | 7,919 | 5,155 | 0 | 0 | 0 | 0 | 7:00 AM | 923 |
| 174 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 5,145 | 7,451 | 4,102 | 1,043 | 226 | 116 | 32,179 | 7:00 AM | 605 |
| 79 St (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 5,133 | 6,456 | 671 | 4,463 | 0 | 0 | 18,220 | 5:00 PM | 709 |
| Cortelyou Rd (![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 5,122 | 6,666 | 4,225 | 897 | 0 | 0 | 22,182 | 8:00 AM | 729 |
| 135 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 5,093 | 6,850 | 3,557 | 1,536 | 438 | 393 | 20,163 | 8:00 AM | 546 |
| Dyckman St (![A](/src/mta_od_data/bullets/A.svg)) | Uptown | 5,089 | 7,149 | 13 | 5,076 | 0 | 0 | 6,561 | 5:00 PM | 573 |
| Fresh Pond Rd (![M](/src/mta_od_data/bullets/M.svg)) | Inbound | 5,080 | 6,389 | 4,889 | 191 | 0 | 0 | 3,181 | 8:00 AM | 806 |
| 15 St-Prospect Park (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Northbound | 5,060 | 6,782 | 4,619 | 442 | 2 | 2 | 25,951 | 8:00 AM | 827 |
| Bedford Park Blvd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 5,059 | 7,844 | 4,807 | 253 | 396 | 198 | 4,587 | 7:00 AM | 772 |
| Clark St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 5,044 | 5,511 | 3,440 | 1,605 | 0 | 0 | 42,746 | 8:00 AM | 661 |
| 15 St-Prospect Park (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 5,038 | 6,745 | 402 | 4,636 | 2 | 2 | 24,120 | 5:00 PM | 648 |
| Prospect Av (![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 5,036 | 6,261 | 977 | 4,059 | 22 | 22 | 35,512 | 5:00 PM | 659 |
| Sutter Av-Rutland Rd (![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 5,017 | 7,088 | 4,339 | 678 | 15 | 15 | 16,467 | 7:00 AM | 682 |
| Kosciuszko St (![J](/src/mta_od_data/bullets/J.svg)) | Manhattan | 5,014 | 6,114 | 3,844 | 1,171 | 19 | 19 | 19,793 | 8:00 AM | 695 |
| 135 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 5,006 | 6,731 | 1,591 | 3,415 | 354 | 351 | 17,685 | 5:00 PM | 463 |
| 18 Av (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 4,990 | 6,590 | 4,511 | 479 | 0 | 0 | 14,870 | 7:00 AM | 809 |
| Woodlawn (![4](/src/mta_od_data/bullets/4.svg)) | Last Stop | 4,984 | 6,972 | 0 | 4,984 | 0 | 0 | 0 | 5:00 PM | 616 |
| 69 St (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 4,980 | 6,490 | 2,511 | 2,469 | 0 | 0 | 80,102 | 5:00 PM | 439 |
| 9 Av (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 4,965 | 5,921 | 4,248 | 717 | 0 | 0 | 28,234 | 8:00 AM | 692 |
| Fort Hamilton Pkwy (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Northbound | 4,958 | 6,286 | 4,691 | 267 | 0 | 0 | 21,701 | 8:00 AM | 861 |
| 207 St (![1](/src/mta_od_data/bullets/1.svg)) | The Bronx | 4,957 | 6,662 | 638 | 4,319 | 0 | 0 | 19,415 | 5:00 PM | 489 |
| New Utrecht Av (![N](/src/mta_od_data/bullets/N.svg)) | Manhattan | 4,948 | 5,835 | 3,461 | 1,487 | 2,634 | 2,634 | 21,107 | 7:00 AM | 596 |
| Clinton-Washington Avs (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 4,938 | 5,518 | 2,782 | 2,156 | 0 | 0 | 25,120 | 8:00 AM | 588 |
| Elder Av (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 4,925 | 6,817 | 479 | 4,446 | 0 | 0 | 16,272 | 5:00 PM | 608 |
| Prospect Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 4,899 | 7,372 | 4,096 | 803 | 0 | 0 | 42,890 | 7:00 AM | 590 |
| 9 Av (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 4,885 | 5,832 | 712 | 4,173 | 41 | 21 | 27,124 | 5:00 PM | 569 |
| Ozone Park-Lefferts Blvd (![A](/src/mta_od_data/bullets/A.svg)) | Last Stop | 4,885 | 7,507 | 0 | 4,885 | 0 | 0 | 0 | 5:00 PM | 826 |
| Parkside Av (![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 4,883 | 5,604 | 4,254 | 629 | 0 | 0 | 32,822 | 8:00 AM | 711 |
| Fresh Pond Rd (![M](/src/mta_od_data/bullets/M.svg)) | Middle Village | 4,849 | 6,103 | 172 | 4,677 | 0 | 0 | 2,981 | 6:00 PM | 646 |
| Norwood-205 St (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 4,840 | 8,926 | 4,840 | 0 | 0 | 0 | 0 | 7:00 AM | 747 |
| New Utrecht Av (![N](/src/mta_od_data/bullets/N.svg)) | Coney Island | 4,837 | 5,693 | 1,294 | 3,543 | 2,395 | 2,395 | 21,064 | 5:00 PM | 533 |
| Norwood-205 St (![D](/src/mta_od_data/bullets/D.svg)) | Last Stop | 4,831 | 8,913 | 0 | 4,831 | 0 | 0 | 0 | 5:00 PM | 605 |
| Lafayette Av (![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 4,823 | 5,622 | 1,764 | 3,059 | 0 | 0 | 26,091 | 6:00 PM | 559 |
| Avenue M (![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 4,819 | 5,941 | 3,460 | 1,359 | 0 | 0 | 14,389 | 8:00 AM | 668 |
| Canal St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 4,818 | 7,763 | 3,658 | 1,160 | 8 | 8 | 24,963 | 5:00 PM | 684 |
| Kings Hwy (![N](/src/mta_od_data/bullets/N.svg)) | Manhattan | 4,816 | 4,621 | 4,313 | 503 | 0 | 0 | 8,142 | 7:00 AM | 775 |
| Canal St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 4,815 | 7,844 | 1,011 | 3,804 | 8 | 8 | 25,828 | 8:00 AM | 581 |
| Kingsbridge Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 4,815 | 8,501 | 4,712 | 103 | 0 | 0 | 9,290 | 7:00 AM | 777 |
| 18 Av (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 4,813 | 6,356 | 432 | 4,381 | 0 | 0 | 14,510 | 5:00 PM | 685 |
| Fort Hamilton Pkwy (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 4,813 | 6,096 | 190 | 4,624 | 0 | 0 | 19,898 | 5:00 PM | 642 |
| Cortelyou Rd (![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 4,812 | 6,261 | 853 | 3,959 | 0 | 0 | 25,719 | 6:00 PM | 563 |
| Classon Av (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 4,807 | 5,995 | 2,342 | 2,466 | 0 | 0 | 25,336 | 8:00 AM | 479 |
| Kosciuszko St (![J](/src/mta_od_data/bullets/J.svg)) | Outbound | 4,803 | 5,870 | 1,175 | 3,627 | 19 | 19 | 18,661 | 6:00 PM | 578 |
| City Hall (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 4,782 | 7,000 | 3,031 | 1,750 | 0 | 0 | 18,678 | 5:00 PM | 547 |
| Halsey St (![J](/src/mta_od_data/bullets/J.svg)) | Outbound | 4,743 | 6,489 | 1,612 | 3,131 | 37 | 37 | 14,747 | 5:00 PM | 552 |
| Prospect Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 4,742 | 7,162 | 875 | 3,867 | 0 | 0 | 39,877 | 4:00 PM | 484 |
| Avenue M (![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 4,721 | 5,823 | 1,363 | 3,358 | 0 | 0 | 19,698 | 5:00 PM | 516 |
| 207 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 4,717 | 6,306 | 4,228 | 490 | 0 | 0 | 19,841 | 7:00 AM | 525 |
| Castle Hill Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 4,711 | 6,889 | 4,369 | 342 | 1 | 1 | 13,402 | 7:00 AM | 768 |
| 77 St (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 4,707 | 6,101 | 4,654 | 53 | 0 | 0 | 14,634 | 7:00 AM | 725 |
| Kingsbridge Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Northbound | 4,677 | 8,266 | 112 | 4,565 | 0 | 0 | 9,163 | 5:00 PM | 581 |
| Van Cortlandt Park-242 St (![1](/src/mta_od_data/bullets/1.svg)) | Manhattan | 4,663 | 7,423 | 4,663 | 0 | 0 | 0 | 0 | 7:00 AM | 753 |
| Fulton St (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 4,659 | 4,903 | 2,179 | 2,480 | 0 | 0 | 25,422 | 8:00 AM | 454 |
| Pelham Bay Park (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 4,656 | 7,499 | 4,656 | 0 | 0 | 0 | 0 | 7:00 AM | 761 |
| Bedford Park Blvd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Northbound | 4,654 | 7,122 | 105 | 4,549 | 92 | 46 | 4,726 | 5:00 PM | 540 |
| Rector St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 4,653 | 7,650 | 3,009 | 1,644 | 0 | 0 | 17,121 | 8:00 AM | 551 |
| 174 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 4,652 | 6,733 | 937 | 3,715 | 6 | 6 | 30,084 | 4:00 PM | 493 |
| Kings Hwy (![N](/src/mta_od_data/bullets/N.svg)) | Coney Island | 4,642 | 4,451 | 484 | 4,158 | 33 | 17 | 8,323 | 5:00 PM | 597 |
| Parkside Av (![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 4,637 | 5,324 | 587 | 4,051 | 0 | 0 | 36,639 | 5:00 PM | 582 |
| West Farms Sq-E Tremont Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 4,636 | 7,545 | 3,611 | 1,025 | 168 | 168 | 29,611 | 7:00 AM | 407 |
| Morrison Av-Soundview (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 4,628 | 6,602 | 508 | 4,120 | 0 | 0 | 12,630 | 5:00 PM | 561 |
| Franklin Av (![S](/src/mta_od_data/bullets/S.svg)) | Prospect Park | 4,618 | 6,273 | 4,618 | 0 | 3,452 | 3,452 | 0 | 5:00 PM | 457 |
| Sterling St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 4,602 | 5,835 | 4,249 | 353 | 0 | 0 | 36,545 | 8:00 AM | 704 |
| 36 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 4,571 | 6,872 | 1,643 | 2,928 | 1,127 | 664 | 46,570 | 10:00 PM | 436 |
| Ralph Av (![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 4,550 | 6,539 | 3,693 | 857 | 0 | 0 | 13,677 | 8:00 AM | 545 |
| Bay Ridge-95 St (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 4,546 | 6,216 | 4,546 | 0 | 0 | 0 | 0 | 7:00 AM | 689 |
| Sutter Av-Rutland Rd (![3](/src/mta_od_data/bullets/3.svg)) | New Lots | 4,523 | 6,417 | 641 | 3,882 | 15 | 15 | 14,992 | 4:00 PM | 496 |
| 62 St (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 4,503 | 5,390 | 2,086 | 2,417 | 2,718 | 2,718 | 23,759 | 7:00 AM | 495 |
| Rockaway Av (![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 4,471 | 6,132 | 3,327 | 1,145 | 0 | 0 | 11,208 | 8:00 AM | 500 |
| 77 St (![R](/src/mta_od_data/bullets/R.svg)) | Bay Ridge | 4,443 | 5,762 | 53 | 4,390 | 0 | 0 | 13,727 | 6:00 PM | 572 |
| Avenue J (![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 4,437 | 6,023 | 1,353 | 3,085 | 0 | 0 | 21,703 | 5:00 PM | 515 |
| Van Cortlandt Park-242 St (![1](/src/mta_od_data/bullets/1.svg)) | Last Stop | 4,436 | 7,065 | 0 | 4,436 | 0 | 0 | 0 | 5:00 PM | 650 |
| Castle Hill Av (![6](/src/mta_od_data/bullets/6.svg)) | Pelham Bay | 4,431 | 6,477 | 345 | 4,086 | 1 | 1 | 12,483 | 5:00 PM | 549 |
| Briarwood (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Jamaica | 4,412 | 5,620 | 596 | 3,816 | 312 | 312 | 35,701 | 5:00 PM | 530 |
| 138 St-Grand Concourse (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 4,409 | 5,090 | 2,505 | 1,904 | 1,079 | 886 | 77,316 | 4:00 PM | 417 |
| West Farms Sq-E Tremont Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 4,402 | 7,192 | 1,046 | 3,356 | 168 | 168 | 27,665 | 4:00 PM | 434 |
| 176 St (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 4,397 | 5,961 | 3,832 | 565 | 0 | 0 | 35,553 | 7:00 AM | 568 |
| 170 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 4,395 | 7,562 | 3,814 | 581 | 0 | 0 | 22,989 | 7:00 AM | 491 |
| Avenue J (![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 4,394 | 5,965 | 3,135 | 1,259 | 0 | 0 | 16,589 | 8:00 AM | 566 |
| Sterling St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Flatbush | 4,382 | 5,558 | 339 | 4,043 | 0 | 0 | 34,510 | 6:00 PM | 569 |
| Gun Hill Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 4,379 | 7,175 | 3,954 | 425 | 5 | 5 | 11,339 | 7:00 AM | 595 |
| Classon Av (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 4,373 | 5,472 | 2,362 | 2,011 | 0 | 0 | 24,915 | 8:00 AM | 477 |
| Rector St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 4,330 | 7,117 | 1,558 | 2,772 | 0 | 0 | 17,800 | 5:00 PM | 478 |
| Lafayette Av (![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 4,284 | 5,002 | 2,713 | 1,571 | 0 | 0 | 27,928 | 8:00 AM | 529 |
| 18 Av (![N](/src/mta_od_data/bullets/N.svg)) | Manhattan | 4,275 | 3,927 | 3,640 | 635 | 0 | 0 | 18,954 | 7:00 AM | 578 |
| City Hall (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 4,263 | 6,257 | 1,463 | 2,800 | 0 | 0 | 19,348 | 5:00 PM | 426 |
| Bay Ridge-95 St (![R](/src/mta_od_data/bullets/R.svg)) | Last Stop | 4,258 | 5,825 | 0 | 4,258 | 0 | 0 | 0 | 5:00 PM | 555 |
| Myrtle-Willoughby Avs (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 4,250 | 6,056 | 1,825 | 2,425 | 0 | 0 | 25,650 | 5:00 PM | 427 |
| New Lots Av (![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 4,250 | 5,818 | 4,250 | 0 | 88 | 88 | 0 | 7:00 AM | 618 |
| Pelham Bay Park (![6](/src/mta_od_data/bullets/6.svg)) | Last Stop | 4,250 | 6,848 | 0 | 4,250 | 0 | 0 | 0 | 5:00 PM | 568 |
| Grant Av (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 4,230 | 6,238 | 3,842 | 388 | 72 | 72 | 30,701 | 7:00 AM | 639 |
| 18 Av (![N](/src/mta_od_data/bullets/N.svg)) | Coney Island | 4,221 | 3,891 | 618 | 3,603 | 0 | 0 | 18,755 | 5:00 PM | 543 |
| Jamaica-Van Wyck (![E](/src/mta_od_data/bullets/E.svg)) | Manhattan | 4,220 | 5,048 | 3,452 | 768 | 20 | 20 | 43,858 | 7:00 AM | 551 |
| Myrtle-Willoughby Avs (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 4,202 | 5,973 | 2,511 | 1,691 | 0 | 0 | 26,800 | 8:00 AM | 464 |
| Bedford Park Blvd (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 4,194 | 5,551 | 4,100 | 94 | 0 | 0 | 10,574 | 3:00 PM | 514 |
| Jackson Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 4,184 | 5,583 | 3,487 | 697 | 0 | 0 | 46,289 | 8:00 AM | 541 |
| 183 St (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 4,168 | 6,071 | 3,812 | 357 | 0 | 0 | 26,827 | 7:00 AM | 555 |
| Gun Hill Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 4,167 | 6,853 | 507 | 3,660 | 46 | 25 | 10,415 | 4:00 PM | 452 |
| Broadway (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 4,156 | 5,060 | 1,426 | 2,730 | 0 | 0 | 27,034 | 8:00 AM | 424 |
| Woodhaven Blvd (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 4,138 | 4,944 | 2,303 | 1,835 | 72 | 57 | 17,411 | 7:00 AM | 452 |
| Far Rockaway-Mott Av (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 4,123 | 7,127 | 4,123 | 0 | 0 | 0 | 0 | 7:00 AM | 493 |
| Jackson Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 4,104 | 5,493 | 756 | 3,348 | 0 | 0 | 42,989 | 5:00 PM | 412 |
| 138 St-Grand Concourse (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 4,095 | 4,683 | 1,792 | 2,304 | 809 | 751 | 72,429 | 3:00 PM | 362 |
| Ralph Av (![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 4,092 | 5,889 | 766 | 3,326 | 0 | 0 | 12,740 | 5:00 PM | 425 |
| 20 Av (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 4,091 | 5,311 | 3,689 | 402 | 0 | 0 | 11,660 | 7:00 AM | 602 |
| Franklin Av (![S](/src/mta_od_data/bullets/S.svg)) | Last Stop | 4,090 | 5,471 | 0 | 4,090 | 3,229 | 3,229 | 0 | 8:00 AM | 345 |
| Saratoga Av (![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 4,089 | 5,666 | 3,466 | 623 | 100 | 100 | 13,679 | 7:00 AM | 613 |
| Hunters Point Av (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 4,080 | 7,227 | 3,017 | 1,063 | 0 | 0 | 71,338 | 4:00 PM | 537 |
| Bedford Park Blvd (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 4,073 | 5,395 | 92 | 3,982 | 0 | 0 | 10,386 | 4:00 PM | 414 |
| 170 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Northbound | 4,063 | 7,013 | 524 | 3,539 | 0 | 0 | 23,600 | 5:00 PM | 400 |
| 71 St (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 4,063 | 5,929 | 3,460 | 603 | 0 | 0 | 22,715 | 7:00 AM | 643 |
| Rockaway Av (![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 4,051 | 5,565 | 3,033 | 1,018 | 351 | 351 | 11,269 | 7:00 AM | 586 |
| 71 St (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 4,032 | 5,884 | 624 | 3,408 | 0 | 0 | 22,059 | 5:00 PM | 530 |
| Brook Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 4,021 | 6,293 | 3,354 | 666 | 0 | 0 | 32,459 | 7:00 AM | 481 |
| 176 St (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 4,009 | 5,441 | 545 | 3,464 | 0 | 0 | 33,217 | 5:00 PM | 430 |
| Grant Av (![A](/src/mta_od_data/bullets/A.svg)) | Queens | 3,999 | 5,911 | 372 | 3,627 | 72 | 72 | 28,126 | 5:00 PM | 478 |
| Wilson Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 3,990 | 4,723 | 2,912 | 1,078 | 0 | 0 | 28,557 | 8:00 AM | 452 |
| 20 Av (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 3,983 | 5,172 | 378 | 3,604 | 0 | 0 | 11,338 | 5:00 PM | 571 |
| Woodhaven Blvd (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Jamaica | 3,975 | 4,767 | 1,814 | 2,161 | 48 | 45 | 16,990 | 5:00 PM | 390 |
| Howard Beach-JFK (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 3,958 | 3,728 | 3,643 | 315 | 362 | 362 | 9,480 | 4:00 PM | 291 |
| Eastern Pkwy (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 3,945 | 4,496 | 3,144 | 801 | 174 | 174 | 30,898 | 8:00 AM | 537 |
| 183 St (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 3,942 | 5,747 | 351 | 3,591 | 0 | 0 | 25,678 | 4:00 PM | 451 |
| Smith-9 Sts (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Northbound | 3,941 | 5,139 | 3,067 | 874 | 49 | 49 | 44,358 | 4:00 PM | 380 |
| Smith-9 Sts (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 3,937 | 5,141 | 870 | 3,067 | 49 | 49 | 41,859 | 5:00 PM | 335 |
| Forest Av (![M](/src/mta_od_data/bullets/M.svg)) | Inbound | 3,911 | 4,611 | 3,802 | 109 | 0 | 0 | 7,961 | 7:00 AM | 566 |
| Lorimer St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Outbound | 3,904 | 5,994 | 2,202 | 1,703 | 77 | 39 | 31,476 | 8:00 AM | 627 |
| Eastern Pkwy (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Outbound | 3,889 | 4,432 | 714 | 3,175 | 183 | 179 | 33,531 | 6:00 PM | 479 |
| New Lots Av (![3](/src/mta_od_data/bullets/3.svg)) | Last Stop | 3,888 | 5,323 | 0 | 3,888 | 88 | 88 | 0 | 5:00 PM | 429 |
| 62 St (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 3,886 | 4,657 | 2,252 | 1,634 | 2,311 | 2,311 | 23,260 | 5:00 PM | 412 |
| Jamaica-Van Wyck (![E](/src/mta_od_data/bullets/E.svg)) | Jamaica | 3,877 | 4,652 | 637 | 3,241 | 20 | 20 | 36,059 | 4:00 PM | 448 |
| Lorimer St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Manhattan | 3,866 | 5,914 | 1,648 | 2,219 | 149 | 74 | 27,805 | 5:00 PM | 589 |
| 103 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 3,860 | 5,069 | 3,044 | 816 | 0 | 0 | 24,422 | 8:00 AM | 527 |
| Marble Hill-225 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 3,859 | 5,480 | 3,707 | 152 | 0 | 0 | 15,101 | 7:00 AM | 507 |
| Knickerbocker Av (![M](/src/mta_od_data/bullets/M.svg)) | Inbound | 3,857 | 5,117 | 2,592 | 1,265 | 0 | 0 | 11,864 | 8:00 AM | 465 |
| Hunters Point Av (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 3,855 | 6,849 | 937 | 2,919 | 0 | 0 | 79,864 | 8:00 AM | 494 |
| 238 St (![1](/src/mta_od_data/bullets/1.svg)) | Van Cortlandt | 3,840 | 4,569 | 54 | 3,786 | 92 | 46 | 4,382 | 5:00 PM | 563 |
| Rockaway Av (![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 3,839 | 5,295 | 907 | 2,932 | 0 | 0 | 10,573 | 5:00 PM | 400 |
| Marble Hill-225 St (![1](/src/mta_od_data/bullets/1.svg)) | The Bronx | 3,830 | 5,438 | 139 | 3,690 | 0 | 0 | 14,805 | 5:00 PM | 457 |
| Botanic Garden (![S](/src/mta_od_data/bullets/S.svg)) | Prospect Park | 3,817 | 5,110 | 1,404 | 2,413 | 2,654 | 2,654 | 2,765 | 8:00 AM | 357 |
| Brook Av (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 3,792 | 5,936 | 674 | 3,119 | 0 | 0 | 28,600 | 5:00 PM | 372 |
| 103 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 3,784 | 4,963 | 801 | 2,983 | 0 | 0 | 24,615 | 5:00 PM | 387 |
| Beverly Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 3,779 | 4,549 | 3,620 | 158 | 0 | 0 | 20,461 | 7:00 AM | 578 |
| Broadway (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 3,776 | 4,542 | 2,575 | 1,200 | 0 | 0 | 28,556 | 8:00 AM | 363 |
| Wilson Av (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 3,756 | 4,431 | 938 | 2,818 | 0 | 0 | 26,210 | 5:00 PM | 374 |
| 238 St (![1](/src/mta_od_data/bullets/1.svg)) | Manhattan | 3,752 | 4,424 | 3,745 | 6 | 0 | 0 | 4,657 | 7:00 AM | 557 |
| Saratoga Av (![3](/src/mta_od_data/bullets/3.svg)) | New Lots | 3,749 | 5,216 | 551 | 3,198 | 100 | 100 | 12,435 | 6:00 PM | 415 |
| Neck Rd (![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 3,707 | 4,651 | 3,122 | 585 | 0 | 0 | 10,742 | 7:00 AM | 606 |
| Westchester Sq-E Tremont Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 3,698 | 6,544 | 3,487 | 211 | 0 | 0 | 8,653 | 7:00 AM | 387 |
| Forest Av (![M](/src/mta_od_data/bullets/M.svg)) | Middle Village | 3,693 | 4,356 | 98 | 3,595 | 0 | 0 | 7,560 | 5:00 PM | 497 |
| 20 Av (![N](/src/mta_od_data/bullets/N.svg)) | Manhattan | 3,692 | 3,871 | 3,271 | 421 | 0 | 0 | 16,318 | 7:00 AM | 536 |
| Bowery (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Downtown | 3,685 | 4,779 | 1,544 | 2,141 | 0 | 0 | 24,005 | 8:00 AM | 289 |
| W 8 St-NY Aquarium (![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 3,666 | 4,639 | 3,510 | 155 | 1,553 | 1,553 | 11,856 | 8:00 AM | 326 |
| Fort Hamilton Pkwy (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 3,653 | 4,248 | 2,701 | 952 | 0 | 0 | 26,250 | 8:00 AM | 420 |
| W 8 St-NY Aquarium (![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Coney Island | 3,615 | 4,582 | 126 | 3,489 | 1,553 | 1,553 | 10,696 | 5:00 PM | 331 |
| Fort Hamilton Pkwy (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 3,606 | 4,193 | 951 | 2,655 | 0 | 0 | 25,124 | 5:00 PM | 343 |
| 39 Av-Dutch Kills (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Astoria | 3,602 | 2,904 | 398 | 3,205 | 0 | 0 | 44,935 | 6:00 PM | 354 |
| Mt Eden Av (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 3,588 | 5,282 | 3,082 | 506 | 0 | 0 | 38,879 | 7:00 AM | 479 |
| Bergen St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Outbound | 3,561 | 3,877 | 681 | 2,880 | 8 | 8 | 39,377 | 6:00 PM | 484 |
| E 149 St (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 3,560 | 4,923 | 3,010 | 551 | 0 | 0 | 27,486 | 7:00 AM | 517 |
| Bergen St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 3,553 | 3,883 | 2,914 | 640 | 8 | 8 | 36,618 | 8:00 AM | 627 |
| 163 St-Amsterdam Av (![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 3,550 | 5,035 | 2,907 | 643 | 0 | 0 | 6,935 | 7:00 AM | 386 |
| 36 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 3,541 | 5,502 | 2,363 | 1,178 | 201 | 201 | 40,393 | 8:00 AM | 438 |
| Beverly Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Flatbush | 3,539 | 4,263 | 161 | 3,378 | 0 | 0 | 19,267 | 6:00 PM | 453 |
| Westchester Sq-E Tremont Av (![6](/src/mta_od_data/bullets/6.svg)) | Pelham Bay | 3,517 | 6,221 | 202 | 3,315 | 0 | 0 | 8,013 | 8:00 AM | 332 |
| Kingston Av (![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 3,510 | 4,906 | 3,068 | 441 | 0 | 0 | 16,548 | 8:00 AM | 407 |
| Far Rockaway-Mott Av (![A](/src/mta_od_data/bullets/A.svg)) | Last Stop | 3,509 | 6,069 | 0 | 3,509 | 0 | 0 | 0 | 5:00 PM | 372 |
| Sutphin Blvd (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 3,509 | 4,528 | 3,210 | 299 | 0 | 0 | 24,372 | 7:00 AM | 442 |
| 20 Av (![N](/src/mta_od_data/bullets/N.svg)) | Coney Island | 3,505 | 3,681 | 408 | 3,097 | 0 | 0 | 16,276 | 5:00 PM | 432 |
| Crescent St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 3,503 | 4,861 | 2,604 | 899 | 30 | 21 | 20,315 | 7:00 AM | 455 |
| Crescent St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Outbound | 3,500 | 4,871 | 900 | 2,600 | 18 | 15 | 19,634 | 5:00 PM | 406 |
| Neck Rd (![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 3,495 | 4,389 | 588 | 2,907 | 0 | 0 | 15,757 | 5:00 PM | 475 |
| 182-183 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 3,474 | 5,194 | 3,156 | 318 | 0 | 0 | 14,478 | 7:00 AM | 424 |
| 190 St (![A](/src/mta_od_data/bullets/A.svg)) | Downtown | 3,473 | 5,158 | 3,302 | 171 | 0 | 0 | 12,035 | 8:00 AM | 553 |
| 80 St (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 3,473 | 4,756 | 3,088 | 385 | 70 | 70 | 28,001 | 7:00 AM | 510 |
| St Lawrence Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 3,469 | 4,592 | 2,937 | 532 | 0 | 0 | 12,999 | 7:00 AM | 482 |
| 39 Av-Dutch Kills (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Manhattan | 3,468 | 2,796 | 3,136 | 332 | 0 | 0 | 45,828 | 8:00 AM | 464 |
| Central Av (![M](/src/mta_od_data/bullets/M.svg)) | Inbound | 3,455 | 4,910 | 2,624 | 831 | 0 | 0 | 13,625 | 8:00 AM | 504 |
| 174-175 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 3,436 | 5,348 | 2,952 | 485 | 0 | 0 | 20,619 | 8:00 AM | 319 |
| Botanic Garden (![S](/src/mta_od_data/bullets/S.svg)) | Franklin Av | 3,436 | 4,546 | 2,270 | 1,166 | 2,407 | 2,407 | 2,300 | 8:00 AM | 294 |
| E 149 St (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 3,422 | 4,748 | 585 | 2,837 | 0 | 0 | 23,948 | 4:00 PM | 391 |
| 190 St (![A](/src/mta_od_data/bullets/A.svg)) | Uptown | 3,406 | 5,051 | 136 | 3,270 | 0 | 0 | 11,501 | 6:00 PM | 397 |
| 25 St (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 3,391 | 4,251 | 2,567 | 823 | 39 | 39 | 37,191 | 8:00 AM | 419 |
| 80 St (![A](/src/mta_od_data/bullets/A.svg)) | Outbound | 3,388 | 4,643 | 341 | 3,047 | 70 | 70 | 25,451 | 5:00 PM | 411 |
| Middle Village-Metropolitan Av (![M](/src/mta_od_data/bullets/M.svg)) | Inbound | 3,372 | 3,926 | 3,372 | 0 | 0 | 0 | 0 | 7:00 AM | 456 |
| 25 Av (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 3,358 | 5,199 | 3,018 | 339 | 0 | 0 | 4,371 | 7:00 AM | 569 |
| Rockaway Av (![3](/src/mta_od_data/bullets/3.svg)) | New Lots | 3,355 | 4,600 | 852 | 2,503 | 351 | 351 | 10,483 | 4:00 PM | 326 |
| Sutphin Blvd (![F](/src/mta_od_data/bullets/F.svg)) | Jamaica | 3,350 | 4,332 | 316 | 3,034 | 0 | 0 | 23,535 | 5:00 PM | 375 |
| Mt Eden Av (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 3,333 | 4,916 | 514 | 2,819 | 0 | 0 | 36,166 | 5:00 PM | 347 |
| Bowery (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Brooklyn | 3,330 | 4,317 | 1,796 | 1,534 | 0 | 0 | 20,770 | 5:00 PM | 393 |
| 65 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 3,325 | 4,122 | 1,959 | 1,367 | 7 | 7 | 30,848 | 7:00 AM | 364 |
| Freeman St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 3,316 | 4,525 | 2,831 | 485 | 0 | 0 | 35,795 | 7:00 AM | 443 |
| Avenue U (![N](/src/mta_od_data/bullets/N.svg)) | Manhattan | 3,306 | 3,470 | 3,010 | 296 | 0 | 0 | 5,635 | 7:00 AM | 530 |
| Freeman St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 3,260 | 4,454 | 505 | 2,756 | 0 | 0 | 33,295 | 5:00 PM | 364 |
| Eastchester-Dyre Av (![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 3,254 | 5,203 | 3,254 | 0 | 0 | 0 | 0 | 7:00 AM | 469 |
| 25 Av (![D](/src/mta_od_data/bullets/D.svg)) | Coney Island | 3,217 | 4,980 | 309 | 2,908 | 0 | 0 | 4,285 | 6:00 PM | 420 |
| Knickerbocker Av (![M](/src/mta_od_data/bullets/M.svg)) | Middle Village | 3,206 | 4,279 | 1,118 | 2,088 | 0 | 0 | 11,556 | 4:00 PM | 343 |
| Avenue U (![N](/src/mta_od_data/bullets/N.svg)) | Coney Island | 3,172 | 3,327 | 238 | 2,934 | 0 | 0 | 5,872 | 6:00 PM | 395 |
| Gun Hill Rd (![5](/src/mta_od_data/bullets/5.svg)) | Eastchester | 3,167 | 4,500 | 60 | 3,108 | 0 | 0 | 4,990 | 5:00 PM | 414 |
| Gun Hill Rd (![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 3,167 | 4,498 | 3,107 | 60 | 0 | 0 | 5,275 | 7:00 AM | 495 |
| Kingston Av (![3](/src/mta_od_data/bullets/3.svg)) | Outbound | 3,164 | 4,442 | 426 | 2,738 | 0 | 0 | 19,390 | 5:00 PM | 369 |
| Middle Village-Metropolitan Av (![M](/src/mta_od_data/bullets/M.svg)) | Last Stop | 3,153 | 3,673 | 0 | 3,153 | 0 | 0 | 0 | 4:00 PM | 358 |
| Ditmas Av (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 3,146 | 4,208 | 2,520 | 626 | 0 | 0 | 14,589 | 8:00 AM | 440 |
| Wakefield-241 St (![2](/src/mta_od_data/bullets/2.svg)) | Manhattan | 3,146 | 4,673 | 3,146 | 0 | 0 | 0 | 0 | 7:00 AM | 446 |
| Pennsylvania Av (![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 3,144 | 5,008 | 3,098 | 46 | 245 | 245 | 6,196 | 7:00 AM | 385 |
| Allerton Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 3,119 | 5,440 | 2,842 | 277 | 0 | 0 | 16,715 | 7:00 AM | 483 |
| 25 St (![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 3,105 | 3,884 | 687 | 2,418 | 39 | 39 | 34,071 | 5:00 PM | 347 |
| Beverley Rd (![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 3,077 | 3,274 | 2,648 | 429 | 0 | 0 | 25,977 | 8:00 AM | 447 |
| Pennsylvania Av (![3](/src/mta_od_data/bullets/3.svg)) | New Lots | 3,067 | 4,885 | 47 | 3,020 | 245 | 245 | 5,735 | 5:00 PM | 337 |
| 182-183 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Northbound | 3,062 | 4,592 | 223 | 2,839 | 0 | 0 | 15,161 | 3:00 PM | 300 |
| 174-175 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Northbound | 3,059 | 4,772 | 410 | 2,649 | 0 | 0 | 21,476 | 8:00 AM | 258 |
| Eastchester-Dyre Av (![5](/src/mta_od_data/bullets/5.svg)) | Last Stop | 3,050 | 4,878 | 0 | 3,050 | 0 | 0 | 0 | 6:00 PM | 397 |
| 163 St-Amsterdam Av (![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 3,023 | 4,291 | 386 | 2,637 | 0 | 0 | 5,644 | 5:00 PM | 321 |
| Allerton Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 3,022 | 5,272 | 265 | 2,757 | 0 | 0 | 15,347 | 6:00 PM | 346 |
| New Lots Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 3,013 | 4,666 | 2,831 | 182 | 268 | 268 | 13,675 | 7:00 AM | 381 |
| Broad Channel (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Inbound | 2,993 | 5,825 | 1,475 | 1,518 | 2,765 | 1,496 | 8,320 | 7:00 AM | 249 |
| Central Av (![M](/src/mta_od_data/bullets/M.svg)) | Middle Village | 2,991 | 4,272 | 732 | 2,258 | 0 | 0 | 12,912 | 6:00 PM | 362 |
| Beverley Rd (![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 2,974 | 3,167 | 438 | 2,536 | 0 | 0 | 29,240 | 6:00 PM | 372 |
| St Lawrence Av (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 2,963 | 3,925 | 363 | 2,600 | 0 | 0 | 10,538 | 5:00 PM | 312 |
| President St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 2,955 | 3,859 | 2,521 | 433 | 0 | 0 | 40,361 | 8:00 AM | 435 |
| 65 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 2,954 | 3,678 | 1,215 | 1,738 | 7 | 7 | 37,574 | 4:00 PM | 279 |
| Ditmas Av (![F](/src/mta_od_data/bullets/F.svg)) | Southbound | 2,933 | 3,917 | 602 | 2,331 | 0 | 0 | 12,626 | 5:00 PM | 302 |
| President St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Flatbush | 2,923 | 3,816 | 450 | 2,473 | 2 | 1 | 38,103 | 6:00 PM | 345 |
| New Lots Av (![L](/src/mta_od_data/bullets/L.svg)) | Canarsie | 2,901 | 4,497 | 187 | 2,714 | 268 | 268 | 12,368 | 5:00 PM | 332 |
| 85 St-Forest Pkwy (![J](/src/mta_od_data/bullets/J.svg)) | Manhattan | 2,893 | 5,344 | 1,653 | 1,239 | 17 | 17 | 17,132 | 7:00 AM | 340 |
| Buhre Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 2,883 | 4,101 | 2,807 | 76 | 0 | 0 | 4,580 | 7:00 AM | 569 |
| Broad Channel (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Rockaways | 2,872 | 5,665 | 1,458 | 1,413 | 2,649 | 1,438 | 7,414 | 4:00 PM | 256 |
| 75 St-Elderts Ln (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 2,866 | 3,403 | 1,860 | 1,006 | 12 | 12 | 17,482 | 7:00 AM | 314 |
| Wakefield-241 St (![2](/src/mta_od_data/bullets/2.svg)) | Last Stop | 2,862 | 4,253 | 0 | 2,862 | 0 | 0 | 0 | 4:00 PM | 295 |
| 18 Av (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 2,861 | 3,925 | 2,221 | 641 | 0 | 0 | 12,995 | 7:00 AM | 384 |
| 75 St-Elderts Ln (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Jamaica | 2,843 | 3,385 | 1,010 | 1,833 | 12 | 12 | 17,425 | 7:00 AM | 280 |
| 50 St (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 2,816 | 3,411 | 1,790 | 1,026 | 0 | 0 | 25,412 | 8:00 AM | 343 |
| 75 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 2,771 | 3,854 | 2,372 | 399 | 28 | 28 | 47,789 | 8:00 AM | 442 |
| Chauncey St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 2,749 | 3,973 | 1,519 | 1,230 | 13 | 13 | 15,663 | 8:00 AM | 268 |
| 233 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 2,748 | 4,909 | 2,696 | 52 | 0 | 0 | 5,181 | 7:00 AM | 333 |
| 18 Av (![F](/src/mta_od_data/bullets/F.svg)) | Southbound | 2,733 | 3,747 | 598 | 2,135 | 0 | 0 | 11,094 | 5:00 PM | 301 |
| 85 St-Forest Pkwy (![J](/src/mta_od_data/bullets/J.svg)) | Jamaica | 2,733 | 5,064 | 1,183 | 1,549 | 17 | 17 | 16,739 | 5:00 PM | 260 |
| 75 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Jamaica | 2,732 | 3,813 | 365 | 2,367 | 28 | 28 | 46,709 | 5:00 PM | 353 |
| 50 St (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 2,725 | 3,305 | 1,021 | 1,703 | 0 | 0 | 24,371 | 5:00 PM | 273 |
| Flushing Av (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 2,722 | 2,600 | 1,168 | 1,554 | 0 | 0 | 26,907 | 8:00 AM | 265 |
| Avenue H (![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 2,720 | 3,549 | 2,035 | 685 | 0 | 0 | 19,039 | 8:00 AM | 392 |
| Nostrand Av (![3](/src/mta_od_data/bullets/3.svg)) | Outbound | 2,720 | 4,331 | 749 | 1,970 | 0 | 0 | 21,379 | 5:00 PM | 343 |
| Buhre Av (![6](/src/mta_od_data/bullets/6.svg)) | Pelham Bay | 2,710 | 3,851 | 60 | 2,650 | 0 | 0 | 4,190 | 5:00 PM | 373 |
| Howard Beach-JFK (![A](/src/mta_od_data/bullets/A.svg)) | Rockaways | 2,696 | 2,853 | 327 | 2,368 | 362 | 362 | 8,500 | 5:00 PM | 249 |
| Avenue H (![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 2,680 | 3,500 | 695 | 1,985 | 0 | 0 | 24,093 | 5:00 PM | 267 |
| 233 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 2,645 | 4,728 | 47 | 2,598 | 0 | 0 | 4,758 | 4:00 PM | 288 |
| Nostrand Av (![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 2,637 | 4,180 | 1,994 | 643 | 0 | 0 | 18,974 | 8:00 AM | 354 |
| Flushing Av (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 2,616 | 2,489 | 1,531 | 1,085 | 0 | 0 | 28,226 | 5:00 PM | 248 |
| Intervale Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 2,549 | 3,423 | 2,095 | 453 | 0 | 0 | 41,598 | 7:00 AM | 294 |
| Van Siclen Av (![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 2,528 | 3,287 | 2,268 | 260 | 2 | 2 | 5,830 | 7:00 AM | 405 |
| Van Siclen Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 2,517 | 2,871 | 2,005 | 512 | 2 | 2 | 22,557 | 7:00 AM | 364 |
| Seneca Av (![M](/src/mta_od_data/bullets/M.svg)) | Inbound | 2,515 | 3,488 | 2,405 | 110 | 0 | 0 | 11,653 | 7:00 AM | 373 |
| Sutter Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 2,465 | 3,850 | 1,901 | 564 | 296 | 296 | 19,711 | 7:00 AM | 273 |
| Van Siclen Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Outbound | 2,436 | 2,779 | 567 | 1,869 | 2 | 2 | 22,530 | 5:00 PM | 264 |
| Pelham Pkwy (![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 2,429 | 3,459 | 2,276 | 152 | 0 | 0 | 8,230 | 7:00 AM | 438 |
| 145 St (![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 2,421 | 3,409 | 2,421 | 0 | 0 | 0 | 2,349 | 7:00 AM | 340 |
| Longwood Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 2,407 | 3,307 | 1,882 | 525 | 0 | 0 | 26,156 | 7:00 AM | 290 |
| 88 St (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 2,401 | 3,310 | 2,199 | 202 | 92 | 92 | 26,188 | 7:00 AM | 436 |
| Intervale Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 2,398 | 3,226 | 467 | 1,931 | 0 | 0 | 38,821 | 4:00 PM | 237 |
| Ocean Pkwy (![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 2,381 | 3,321 | 1,996 | 385 | 0 | 0 | 9,961 | 8:00 AM | 268 |
| Bay 50 St (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 2,356 | 2,861 | 1,913 | 442 | 0 | 0 | 2,798 | 7:00 AM | 323 |
| Seneca Av (![M](/src/mta_od_data/bullets/M.svg)) | Middle Village | 2,354 | 3,260 | 128 | 2,226 | 0 | 0 | 11,027 | 5:00 PM | 307 |
| Harlem-148 St (![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 2,349 | 3,808 | 2,349 | 0 | 0 | 0 | 0 | 7:00 AM | 320 |
| Ocean Pkwy (![Q](/src/mta_od_data/bullets/Q.svg)) | Coney Island | 2,345 | 3,267 | 402 | 1,943 | 0 | 0 | 10,402 | 6:00 PM | 237 |
| Pelham Pkwy (![5](/src/mta_od_data/bullets/5.svg)) | Eastchester | 2,345 | 3,361 | 194 | 2,152 | 0 | 0 | 7,904 | 6:00 PM | 290 |
| 88 St (![A](/src/mta_od_data/bullets/A.svg)) | Outbound | 2,334 | 3,218 | 186 | 2,148 | 92 | 92 | 23,644 | 5:00 PM | 318 |
| Hewes St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Outbound | 2,328 | 3,637 | 1,429 | 899 | 26 | 13 | 33,268 | 8:00 AM | 345 |
| Bay 50 St (![D](/src/mta_od_data/bullets/D.svg)) | Coney Island | 2,310 | 2,807 | 443 | 1,867 | 0 | 0 | 2,727 | 5:00 PM | 232 |
| Sutter Av (![L](/src/mta_od_data/bullets/L.svg)) | Canarsie | 2,308 | 3,602 | 515 | 1,793 | 296 | 296 | 18,876 | 5:00 PM | 222 |
| Kings Hwy (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 2,304 | 3,591 | 1,887 | 417 | 0 | 0 | 7,567 | 7:00 AM | 326 |
| Cypress Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 2,303 | 3,716 | 1,946 | 357 | 0 | 0 | 31,179 | 7:00 AM | 258 |
| East 105 St (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 2,290 | 3,731 | 2,224 | 66 | 26 | 26 | 11,633 | 7:00 AM | 340 |
| Van Siclen Av (![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 2,280 | 2,969 | 208 | 2,072 | 2 | 2 | 5,499 | 5:00 PM | 283 |
| 104 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 2,278 | 2,907 | 1,043 | 1,235 | 1 | 1 | 16,976 | 4:00 PM | 190 |
| 145 St (![3](/src/mta_od_data/bullets/3.svg)) | Harlem | 2,278 | 3,209 | 0 | 2,278 | 0 | 0 | 2,159 | 5:00 PM | 254 |
| Longwood Av (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 2,263 | 3,128 | 473 | 1,789 | 0 | 0 | 22,744 | 4:00 PM | 205 |
| Norwood Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Outbound | 2,261 | 3,677 | 467 | 1,794 | 43 | 43 | 20,500 | 5:00 PM | 270 |
| Norwood Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 2,242 | 3,635 | 1,781 | 461 | 43 | 43 | 20,522 | 7:00 AM | 326 |
| 104 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Jamaica | 2,234 | 2,861 | 1,247 | 988 | 1 | 1 | 16,975 | 7:00 AM | 249 |
| Chauncey St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Outbound | 2,214 | 3,211 | 1,000 | 1,214 | 13 | 13 | 15,489 | 6:00 PM | 227 |
| Avenue N (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 2,206 | 3,218 | 1,883 | 323 | 0 | 0 | 10,612 | 8:00 AM | 353 |
| Nereid Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 2,197 | 3,739 | 2,142 | 55 | 110 | 55 | 3,091 | 6:00 AM | 366 |
| 225 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 2,174 | 3,977 | 2,098 | 76 | 0 | 0 | 7,801 | 7:00 AM | 331 |
| East 105 St (![L](/src/mta_od_data/bullets/L.svg)) | Canarsie | 2,173 | 3,532 | 68 | 2,106 | 55 | 40 | 10,449 | 5:00 PM | 232 |
| Morris Park (![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 2,170 | 2,723 | 2,097 | 73 | 0 | 0 | 10,433 | 7:00 AM | 421 |
| Shepherd Av (![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 2,164 | 3,513 | 1,838 | 326 | 1 | 1 | 4,252 | 7:00 AM | 272 |
| Harlem-148 St (![3](/src/mta_od_data/bullets/3.svg)) | Last Stop | 2,159 | 3,501 | 0 | 2,159 | 0 | 0 | 0 | 5:00 PM | 249 |
| Avenue P (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 2,151 | 2,781 | 1,816 | 335 | 0 | 0 | 9,119 | 8:00 AM | 358 |
| Kings Hwy (![F](/src/mta_od_data/bullets/F.svg)) | Southbound | 2,138 | 3,342 | 358 | 1,780 | 0 | 0 | 5,924 | 6:00 PM | 235 |
| Avenue X (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 2,137 | 2,796 | 1,750 | 386 | 0 | 0 | 5,173 | 7:00 AM | 313 |
| Bushwick Av-Aberdeen St (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 2,135 | 2,294 | 1,593 | 543 | 1 | 1 | 28,042 | 8:00 AM | 215 |
| 155 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Downtown | 2,133 | 3,776 | 1,477 | 656 | 0 | 0 | 38,619 | 8:00 AM | 251 |
| Hewes St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Manhattan | 2,131 | 3,323 | 816 | 1,315 | 25 | 13 | 29,535 | 5:00 PM | 309 |
| Cypress Av (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 2,128 | 3,431 | 330 | 1,798 | 0 | 0 | 27,476 | 7:00 AM | 186 |
| Atlantic Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 2,122 | 1,704 | 1,648 | 474 | 101 | 101 | 21,138 | 7:00 AM | 313 |
| Baychester Av (![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 2,117 | 4,054 | 2,099 | 18 | 0 | 0 | 3,237 | 7:00 AM | 329 |
| 155 St (![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 2,097 | 3,073 | 1,818 | 279 | 0 | 0 | 9,563 | 8:00 AM | 252 |
| 111 St (![J](/src/mta_od_data/bullets/J.svg)) | Manhattan | 2,078 | 1,305 | 987 | 1,092 | 7 | 7 | 17,379 | 7:00 AM | 193 |
| Atlantic Av (![L](/src/mta_od_data/bullets/L.svg)) | Canarsie | 2,067 | 1,676 | 552 | 1,515 | 101 | 101 | 20,118 | 4:00 PM | 200 |
| Liberty Av (![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 2,065 | 3,059 | 1,894 | 171 | 1 | 1 | 7,927 | 7:00 AM | 227 |
| 155 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | The Bronx | 2,064 | 3,669 | 672 | 1,393 | 0 | 0 | 36,609 | 4:00 PM | 180 |
| 21 St (![G](/src/mta_od_data/bullets/G.svg)) | Brooklyn | 2,056 | 2,238 | 1,454 | 602 | 0 | 0 | 28,792 | 5:00 PM | 246 |
| 219 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 2,054 | 3,541 | 1,960 | 95 | 0 | 0 | 9,804 | 7:00 AM | 353 |
| Avenue N (![F](/src/mta_od_data/bullets/F.svg)) | Southbound | 2,051 | 2,997 | 289 | 1,762 | 0 | 0 | 8,823 | 5:00 PM | 253 |
| 121 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 2,043 | 2,552 | 1,117 | 926 | 36 | 36 | 17,293 | 8:00 AM | 192 |
| Baychester Av (![5](/src/mta_od_data/bullets/5.svg)) | Eastchester | 2,040 | 3,907 | 20 | 2,020 | 5 | 2 | 3,030 | 6:00 PM | 269 |
| 225 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 2,034 | 3,721 | 69 | 1,965 | 0 | 0 | 7,287 | 4:00 PM | 236 |
| Avenue P (![F](/src/mta_od_data/bullets/F.svg)) | Southbound | 2,027 | 2,627 | 309 | 1,718 | 0 | 0 | 7,394 | 5:00 PM | 265 |
| 86 St (![N](/src/mta_od_data/bullets/N.svg)) | Manhattan | 2,015 | 2,386 | 1,778 | 237 | 2 | 1 | 4,153 | 7:00 AM | 265 |
| Morris Park (![5](/src/mta_od_data/bullets/5.svg)) | Eastchester | 2,012 | 2,527 | 73 | 1,940 | 0 | 0 | 9,982 | 6:00 PM | 285 |
| Liberty Av (![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 2,007 | 2,980 | 180 | 1,827 | 1 | 1 | 7,391 | 5:00 PM | 210 |
| 86 St (![N](/src/mta_od_data/bullets/N.svg)) | Coney Island | 2,000 | 2,358 | 258 | 1,741 | 115 | 57 | 4,368 | 5:00 PM | 205 |
| Van Siclen Av (![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 1,992 | 3,168 | 1,992 | 0 | 167 | 167 | 4,250 | 7:00 AM | 295 |
| 215 St (![1](/src/mta_od_data/bullets/1.svg)) | The Bronx | 1,968 | 1,930 | 205 | 1,762 | 0 | 0 | 18,290 | 3:00 PM | 178 |
| Burke Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 1,961 | 3,517 | 1,830 | 131 | 0 | 0 | 15,162 | 7:00 AM | 290 |
| Nereid Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 1,952 | 3,351 | 4 | 1,947 | 8 | 4 | 2,858 | 5:00 PM | 236 |
| Cleveland St (![J](/src/mta_od_data/bullets/J.svg)) | Manhattan | 1,951 | 3,342 | 1,448 | 502 | 13 | 13 | 21,740 | 7:00 AM | 264 |
| Cleveland St (![J](/src/mta_od_data/bullets/J.svg)) | Outbound | 1,942 | 3,336 | 514 | 1,428 | 13 | 13 | 21,296 | 5:00 PM | 187 |
| Avenue X (![F](/src/mta_od_data/bullets/F.svg)) | Coney Island | 1,930 | 2,535 | 307 | 1,623 | 0 | 0 | 3,621 | 5:00 PM | 211 |
| 111 St (![J](/src/mta_od_data/bullets/J.svg)) | Jamaica | 1,920 | 1,207 | 1,032 | 887 | 7 | 7 | 17,173 | 7:00 AM | 184 |
| Shepherd Av (![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 1,906 | 3,095 | 215 | 1,691 | 1 | 1 | 4,016 | 5:00 PM | 217 |
| 121 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Jamaica | 1,896 | 2,362 | 870 | 1,026 | 36 | 36 | 17,379 | 6:00 PM | 184 |
| Van Siclen Av (![3](/src/mta_od_data/bullets/3.svg)) | New Lots | 1,894 | 3,010 | 0 | 1,894 | 167 | 167 | 3,888 | 5:00 PM | 237 |
| 155 St (![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 1,860 | 2,728 | 189 | 1,671 | 0 | 0 | 8,092 | 5:00 PM | 184 |
| 215 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 1,856 | 1,816 | 1,689 | 167 | 0 | 0 | 18,641 | 7:00 AM | 253 |
| 219 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 1,850 | 3,189 | 90 | 1,761 | 0 | 0 | 9,162 | 5:00 PM | 214 |
| Zerega Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 1,834 | 2,784 | 1,719 | 115 | 0 | 0 | 12,025 | 7:00 AM | 306 |
| Bronx Park East (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 1,831 | 2,734 | 1,586 | 246 | 0 | 0 | 22,710 | 7:00 AM | 313 |
| Alabama Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Outbound | 1,809 | 2,442 | 964 | 845 | 8 | 8 | 24,813 | 4:00 PM | 174 |
| Burke Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 1,778 | 3,171 | 85 | 1,692 | 0 | 0 | 13,920 | 6:00 PM | 217 |
| Bushwick Av-Aberdeen St (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 1,776 | 1,899 | 353 | 1,422 | 1 | 1 | 25,725 | 6:00 PM | 178 |
| Bronx Park East (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 1,746 | 2,604 | 234 | 1,512 | 0 | 0 | 21,158 | 5:00 PM | 220 |
| Zerega Av (![6](/src/mta_od_data/bullets/6.svg)) | Pelham Bay | 1,705 | 2,583 | 103 | 1,603 | 0 | 0 | 11,225 | 5:00 PM | 200 |
| 111 St (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 1,688 | 2,737 | 1,688 | 0 | 0 | 0 | 5,155 | 7:00 AM | 347 |
| Avenue U (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 1,686 | 2,100 | 1,373 | 313 | 0 | 0 | 6,610 | 7:00 AM | 234 |
| Beach 67 St (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 1,640 | 3,479 | 1,463 | 178 | 0 | 0 | 6,742 | 7:00 AM | 214 |
| 111 St (![A](/src/mta_od_data/bullets/A.svg)) | Ozone Park | 1,633 | 2,648 | 0 | 1,633 | 0 | 0 | 4,885 | 6:00 PM | 255 |
| E 143 St-St Mary's St (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 1,625 | 1,211 | 1,332 | 292 | 0 | 0 | 30,204 | 8:00 AM | 197 |
| Alabama Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 1,619 | 2,180 | 785 | 835 | 31 | 19 | 25,843 | 7:00 AM | 204 |
| Middletown Rd (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 1,613 | 2,194 | 1,546 | 68 | 0 | 0 | 7,319 | 7:00 AM | 331 |
| Beach 67 St (![A](/src/mta_od_data/bullets/A.svg)) | Far Rockaway | 1,562 | 3,295 | 152 | 1,410 | 0 | 0 | 5,960 | 5:00 PM | 192 |
| E 143 St-St Mary's St (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 1,560 | 1,162 | 270 | 1,290 | 0 | 0 | 26,515 | 7:00 AM | 180 |
| Park Pl (![S](/src/mta_od_data/bullets/S.svg)) | Prospect Park | 1,558 | 1,909 | 1,059 | 499 | 0 | 0 | 4,119 | 8:00 AM | 167 |
| 55 St (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 1,545 | 2,233 | 1,069 | 476 | 0 | 0 | 25,369 | 8:00 AM | 180 |
| Avenue U (![F](/src/mta_od_data/bullets/F.svg)) | Coney Island | 1,529 | 1,916 | 246 | 1,283 | 0 | 0 | 4,998 | 6:00 PM | 166 |
| Middletown Rd (![6](/src/mta_od_data/bullets/6.svg)) | Pelham Bay | 1,487 | 2,018 | 56 | 1,431 | 0 | 0 | 6,784 | 5:00 PM | 197 |
| 55 St (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 1,481 | 2,146 | 463 | 1,018 | 0 | 0 | 24,374 | 8:00 AM | 152 |
| 104 St (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 1,426 | 1,925 | 1,396 | 29 | 0 | 0 | 6,813 | 7:00 AM | 244 |
| Neptune Av (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 1,368 | 1,710 | 953 | 415 | 0 | 0 | 4,606 | 7:00 AM | 181 |
| 104 St (![A](/src/mta_od_data/bullets/A.svg)) | Ozone Park | 1,360 | 1,837 | 29 | 1,331 | 0 | 0 | 6,488 | 5:00 PM | 186 |
| Whitlock Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 1,334 | 1,973 | 1,149 | 185 | 0 | 0 | 23,647 | 7:00 AM | 206 |
| Whitlock Av (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 1,327 | 1,973 | 212 | 1,115 | 0 | 0 | 20,506 | 5:00 PM | 146 |
| 21 St (![G](/src/mta_od_data/bullets/G.svg)) | Court Square | 1,297 | 1,403 | 180 | 1,117 | 0 | 0 | 28,547 | 8:00 AM | 166 |
| Beach 60 St (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 1,259 | 3,312 | 1,100 | 159 | 0 | 0 | 5,819 | 7:00 AM | 159 |
| Park Pl (![S](/src/mta_od_data/bullets/S.svg)) | Franklin Av | 1,237 | 1,517 | 379 | 858 | 0 | 0 | 3,711 | 5:00 PM | 110 |
| Avenue I (![F](/src/mta_od_data/bullets/F.svg)) | Southbound | 1,233 | 2,065 | 340 | 892 | 0 | 0 | 10,799 | 7:00 AM | 124 |
| Avenue I (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 1,221 | 2,048 | 898 | 323 | 0 | 0 | 12,737 | 8:00 AM | 134 |
| Beach 60 St (![A](/src/mta_od_data/bullets/A.svg)) | Far Rockaway | 1,154 | 3,020 | 134 | 1,020 | 0 | 0 | 5,091 | 5:00 PM | 122 |
| Neptune Av (![F](/src/mta_od_data/bullets/F.svg)) | Coney Island | 1,111 | 1,389 | 282 | 829 | 0 | 0 | 3,099 | 5:00 PM | 112 |
| Beach 25 St (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 1,110 | 2,878 | 1,032 | 78 | 0 | 0 | 4,045 | 7:00 AM | 165 |
| Aqueduct Racetrack (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 1,050 | 3,402 | 501 | 550 | 0 | 0 | 13,294 | 5:00 PM | 103 |
| Beach 25 St (![A](/src/mta_od_data/bullets/A.svg)) | Far Rockaway | 1,018 | 2,634 | 67 | 950 | 0 | 0 | 3,442 | 6:00 PM | 115 |
| Cypress Hills (![J](/src/mta_od_data/bullets/J.svg)) | Queens | 956 | 2,355 | 381 | 575 | 14 | 14 | 18,550 | 4:00 PM | 98 |
| Cypress Hills (![J](/src/mta_od_data/bullets/J.svg)) | Manhattan | 943 | 2,321 | 587 | 355 | 14 | 14 | 19,061 | 7:00 AM | 118 |
| Bay Pkwy (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 915 | 1,335 | 740 | 175 | 0 | 0 | 12,321 | 7:00 AM | 148 |
| Aqueduct-N Conduit Av (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 877 | 1,545 | 799 | 78 | 169 | 169 | 13,045 | 7:00 AM | 127 |
| Bay Pkwy (![F](/src/mta_od_data/bullets/F.svg)) | Southbound | 859 | 1,256 | 152 | 707 | 0 | 0 | 10,433 | 5:00 PM | 106 |
| Aqueduct-N Conduit Av (![A](/src/mta_od_data/bullets/A.svg)) | Rockaways | 851 | 1,513 | 76 | 776 | 169 | 169 | 10,793 | 5:00 PM | 127 |
| Rockaway Park-Beach 116 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Inbound | 616 | 1,003 | 616 | 0 | 0 | 0 | 0 | 7:00 AM | 63 |
| Beach 36 St (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 579 | 1,619 | 536 | 44 | 0 | 0 | 5,033 | 7:00 AM | 90 |
| Beach 90 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Inbound | 560 | 1,341 | 537 | 23 | 0 | 0 | 1,096 | 7:00 AM | 82 |
| Beach 90 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Rockaway Park | 560 | 1,336 | 17 | 543 | 0 | 0 | 959 | 5:00 PM | 69 |
| Beach 44 St (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 542 | 1,165 | 475 | 66 | 0 | 0 | 5,503 | 7:00 AM | 74 |
| Beach 36 St (![A](/src/mta_od_data/bullets/A.svg)) | Far Rockaway | 516 | 1,413 | 28 | 488 | 0 | 0 | 4,364 | 5:00 PM | 61 |
| Rockaway Park-Beach 116 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Last Stop | 491 | 799 | 0 | 491 | 0 | 0 | 0 | 5:00 PM | 46 |
| Beach 44 St (![A](/src/mta_od_data/bullets/A.svg)) | Far Rockaway | 482 | 1,033 | 54 | 427 | 0 | 0 | 4,798 | 5:00 PM | 50 |
| Beach 98 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Inbound | 321 | 682 | 308 | 13 | 0 | 0 | 811 | 7:00 AM | 41 |
| Beach 98 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Rockaway Park | 298 | 632 | 9 | 289 | 0 | 0 | 686 | 6:00 PM | 31 |
| Beach 105 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Inbound | 216 | 330 | 212 | 4 | 0 | 0 | 612 | 7:00 AM | 34 |
| Beach 105 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Rockaway Park | 204 | 310 | 0 | 204 | 0 | 0 | 491 | 5:00 PM | 23 |

</details>

## Charts

### Riders On and Off by Station Direction

<details open>
<summary>Chart</summary>

![Riders On and Off by Station Direction](by_station_direction-riders.svg)

</details>
