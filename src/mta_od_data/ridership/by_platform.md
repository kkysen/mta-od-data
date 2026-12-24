# Ridership by Platform

Average weekday riders with fare evaders, over 103 weekdays from 2025-08-19 to 2025-12-22 (as `raptor assign-range` routes them).
The 2019 column scales the OD data on these dates to 2019's counted station entries.
The peak hour is the hour, by when it starts, with the most riders in the Aug-Dec 2025 column on its trains there (getting on or off at a place, boarding a route, or joining a line), and those riders.
Platforms are from OpenStreetMap's subway routes (© OpenStreetMap contributors, ODbL), by `mta-od-data build platforms`.
A platform's area is its OpenStreetMap outline's, and its On + Off per m² is its riders getting on or off over the day, or the peak hour, per m² of it: how busy it is for its size, not how many stand on it at once.

Produced by `mta-od-data ridership --by platform --markdown-out src/mta_od_data/ridership/by_platform.md`.

## Table

<details>
<summary>The table</summary>

| Platform | On + Off, Aug-Dec 2025 | On + Off, 2019 | On, Aug-Dec 2025 | Off, Aug-Dec 2025 | Transfers On + Off, Aug-Dec 2025 | Riders Transferring, Aug-Dec 2025 | Staying On, Aug-Dec 2025 | Peak Hour | On + Off in Peak Hour, Aug-Dec 2025 | Area (m²) | On + Off per m², Aug-Dec 2025 | On + Off in Peak Hour per m², Aug-Dec 2025 | Most On Platform At | Most On Platform, Aug-Dec 2025 | Most On Platform per m², Aug-Dec 2025 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 14 St-Union Sq (![L](/src/mta_od_data/bullets/L.svg)) | 177,741 | 206,589 | 89,467 | 88,275 | 146,585 | 146,585 | 82,989 | 5:00 PM | 17,219 | 1,268 | 140.2 | 13.58 | 4:30 PM | 849 | 0.67 |
| Grand Central-42 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Uptown | 174,995 | 229,528 | 77,456 | 97,539 | 93,238 | 72,452 | 126,786 | 5:00 PM | 18,820 | 1,164 | 150.3 | 16.17 | 9:04 AM | 1,086 | 0.93 |
| Times Sq-42 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Downtown | 172,414 | 230,740 | 77,353 | 95,061 | 131,562 | 124,622 | 84,536 | 8:00 AM | 17,902 | 1,121 | 153.8 | 15.97 | 8:40 AM | 783 | 0.70 |
| Times Sq-42 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown | 161,987 | 215,497 | 89,516 | 72,472 | 118,524 | 114,232 | 96,842 | 5:00 PM | 17,003 | 1,176 | 137.8 | 14.46 | 4:19 PM | 719 | 0.61 |
| Grand Central-42 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Downtown | 161,370 | 212,673 | 87,407 | 73,964 | 78,524 | 64,490 | 136,741 | 8:00 AM | 16,890 | 1,159 | 139.2 | 14.57 | 5:57 PM | 637 | 0.55 |
| Jackson Hts-Roosevelt Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 150,310 | 183,499 | 97,687 | 52,623 | 108,210 | 80,990 | 100,822 | 7:00 AM | 19,400 | 1,061 | 141.7 | 18.29 | 9:07 AM | 878 | 0.83 |
| Grand Central-42 St (![7](/src/mta_od_data/bullets/7.svg)) | 146,071 | 180,109 | 71,747 | 74,324 | 83,736 | 83,736 | 102,722 | 5:00 PM | 15,422 | 1,320 | 110.7 | 11.69 | 4:09 PM | 621 | 0.47 |
| Times Sq-42 St (![7](/src/mta_od_data/bullets/7.svg)) | 142,643 | 173,065 | 78,055 | 64,588 | 108,957 | 108,944 | 29,052 | 5:00 PM | 14,110 | 1,341 | 106.4 | 10.52 | 4:13 PM | 712 | 0.53 |
| Jackson Hts-Roosevelt Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 139,520 | 170,803 | 52,100 | 87,420 | 100,262 | 73,063 | 90,785 | 5:00 PM | 20,554 | 877 | 159.1 | 23.44 | 4:56 PM | 1,013 | 1.15 |
| 14 St-Union Sq (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Uptown | 131,888 | 171,109 | 84,158 | 47,730 | 94,232 | 77,256 | 129,398 | 5:00 PM | 13,424 | 989 | 133.4 | 13.57 | 9:35 AM | 502 | 0.51 |
| 14 St-Union Sq (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Downtown | 128,813 | 167,678 | 41,073 | 87,740 | 91,130 | 79,089 | 125,313 | 5:00 PM | 13,283 | 1,030 | 125.0 | 12.89 | 5:42 PM | 651 | 0.63 |
| Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 112,950 | 147,267 | 65,902 | 47,047 | 67,919 | 66,835 | 82,579 | 5:00 PM | 10,848 | 1,167 | 96.8 | 9.30 | 8:21 AM | 662 | 0.57 |
| Lexington Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | 106,879 | 142,864 | 49,109 | 57,769 | 58,437 | 58,408 | 178,924 | 5:00 PM | 10,323 | 967 | 110.5 | 10.68 | 8:25 AM | 595 | 0.61 |
| Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 104,532 | 135,694 | 41,512 | 63,019 | 57,649 | 57,167 | 77,329 | 5:00 PM | 10,707 | 1,221 | 85.6 | 8.77 | 6:24 PM | 537 | 0.44 |
| 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 103,936 | 133,515 | 44,768 | 59,168 | 68,583 | 65,122 | 92,000 | 5:00 PM | 11,527 | 1,060 | 98.1 | 10.88 | 5:54 PM | 611 | 0.58 |
| Fulton St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 98,601 | 138,246 | 49,642 | 48,959 | 54,212 | 54,212 | 119,404 | 5:00 PM | 9,883 | 1,461 | 67.5 | 6.77 | 5:50 PM | 446 | 0.31 |
| 125 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Downtown | 97,898 | 140,247 | 45,533 | 52,365 | 77,801 | 46,444 | 95,018 | 7:00 AM | 12,890 | 792 | 123.7 | 16.29 | 9:01 AM | 805 | 1.02 |
| 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 97,229 | 124,978 | 57,325 | 39,904 | 64,878 | 60,018 | 81,512 | 8:00 AM | 9,939 | 1,024 | 94.9 | 9.70 | 9:20 AM | 572 | 0.56 |
| Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 95,550 | 122,086 | 48,300 | 47,250 | 64,883 | 63,287 | 90,324 | 5:00 PM | 9,638 | 1,118 | 85.4 | 8.62 | 8:15 AM | 438 | 0.39 |
| 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Uptown | 94,599 | 133,518 | 52,189 | 42,410 | 47,840 | 43,135 | 117,747 | 5:00 PM | 9,453 | 1,589 | 59.5 | 5.95 | 8:59 AM | 425 | 0.27 |
| 96 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Downtown | 92,076 | 123,057 | 50,131 | 41,945 | 62,404 | 34,715 | 89,390 | 8:00 AM | 11,215 | 728 | 126.4 | 15.40 | 6:04 PM | 572 | 0.78 |
| 42 St-PABT (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown | 90,783 | 121,094 | 42,491 | 48,292 | 44,071 | 39,133 | 91,264 | 5:00 PM | 9,963 | 2,156 | 42.1 | 4.62 | 9:08 AM | 471 | 0.22 |
| 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Downtown | 88,766 | 119,827 | 44,932 | 43,835 | 35,188 | 21,650 | 130,088 | 5:00 PM | 10,563 | 848 | 104.7 | 12.46 | 5:11 PM | 507 | 0.60 |
| Jay St-MetroTech (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 87,983 | 117,525 | 44,664 | 43,318 | 61,527 | 43,360 | 94,972 | 8:00 AM | 11,381 | 923 | 95.3 | 12.33 | 8:39 AM | 770 | 0.83 |
| 34 St-Herald Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 87,024 | 120,996 | 41,309 | 45,714 | 43,728 | 41,992 | 99,039 | 5:00 PM | 8,222 | 1,129 | 77.1 | 7.28 | 8:21 AM | 508 | 0.45 |
| 34 St-Penn Station (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown & Downtown | 85,309 | 126,900 | 42,878 | 42,430 | 3,116 | 3,100 | 156,290 | 5:00 PM | 8,902 | 775 | 110.1 | 11.49 | 4:26 PM | 465 | 0.60 |
| 59 St-Columbus Circle (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)), Downtown | 83,079 | 110,346 | 47,491 | 35,588 | 45,270 | 32,678 | 110,558 | 5:00 PM | 8,209 | 1,136 | 73.2 | 7.23 | 5:59 PM | 489 | 0.43 |
| Queensboro Plaza (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 81,746 | 96,727 | 39,411 | 42,336 | 69,874 | 40,403 | 97,795 | 8:00 AM | 9,881 | 1,023 | 79.9 | 9.66 | 2:23 PM | 528 | 0.52 |
| W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Downtown | 79,293 | 100,886 | 36,573 | 42,720 | 53,041 | 44,237 | 112,676 | 5:00 PM | 10,037 | 883 | 89.8 | 11.37 | 4:41 PM | 503 | 0.57 |
| 59 St-Columbus Circle (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)), Uptown | 78,903 | 105,759 | 34,511 | 44,391 | 40,257 | 28,910 | 103,776 | 5:00 PM | 6,574 | 1,122 | 70.3 | 5.86 | 2:25 PM | 382 | 0.34 |
| Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Uptown | 78,800 | 99,645 | 32,301 | 46,499 | 54,020 | 38,627 | 113,792 | 8:00 AM | 9,440 | 1,094 | 72.0 | 8.63 | 8:08 AM | 579 | 0.53 |
| 34 St-Herald Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 76,835 | 108,643 | 43,504 | 33,330 | 28,900 | 28,881 | 115,151 | 5:00 PM | 8,949 | 1,168 | 65.8 | 7.66 | 5:56 PM | 462 | 0.40 |
| 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Downtown | 75,458 | 108,107 | 29,064 | 46,394 | 30,263 | 30,263 | 134,674 | 5:00 PM | 9,019 | 1,460 | 51.7 | 6.18 | 5:14 PM | 501 | 0.34 |
| Jay St-MetroTech (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![F](/src/mta_od_data/bullets/F.svg)), Outbound | 75,049 | 100,622 | 36,764 | 38,285 | 49,707 | 36,831 | 96,591 | 5:00 PM | 9,178 | 899 | 83.5 | 10.21 | 5:58 PM | 474 | 0.53 |
| 125 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), The Bronx | 74,216 | 106,932 | 41,029 | 33,187 | 54,963 | 35,025 | 98,736 | 5:00 PM | 8,671 | 791 | 93.8 | 10.96 | 4:26 PM | 507 | 0.64 |
| Atlantic Av (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 73,785 | 92,031 | 27,666 | 46,119 | 59,623 | 48,311 | 71,085 | 8:00 AM | 11,137 | 1,109 | 66.5 | 10.04 | 8:51 AM | 771 | 0.70 |
| Flushing-Main St (![7](/src/mta_od_data/bullets/7.svg)), ![7](/src/mta_od_data/bullets/7.svg) | 71,508 | 83,415 | 40,266 | 31,242 | 0 | 0 | 0 | 4:00 PM | 5,403 | 576 | 124.1 | 9.38 | 3:00 PM | 619 | 1.07 |
| Lexington Av/63 St (![M](/src/mta_od_data/bullets/M.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Downtown | 71,417 | 92,556 | 24,224 | 47,194 | 56,187 | 44,829 | 88,849 | 8:00 AM | 8,425 | 1,027 | 69.5 | 8.20 | 8:15 AM | 751 | 0.73 |
| 6 Av (![L](/src/mta_od_data/bullets/L.svg)) | 71,393 | 84,517 | 35,487 | 35,906 | 50,699 | 50,699 | 59,419 | 5:00 PM | 7,016 | 738 | 96.7 | 9.50 | 3:34 PM | 251 | 0.34 |
| 42 St-PABT (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown | 70,332 | 93,149 | 37,962 | 32,370 | 27,173 | 26,185 | 96,874 | 5:00 PM | 7,192 | 1,460 | 48.2 | 4.93 | 6:14 PM | 380 | 0.26 |
| 96 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown | 69,080 | 91,490 | 30,304 | 38,776 | 39,614 | 23,320 | 100,200 | 5:00 PM | 7,768 | 707 | 97.7 | 10.98 | 3:54 PM | 638 | 0.90 |
| 8 Av (![L](/src/mta_od_data/bullets/L.svg)) | 68,701 | 79,311 | 33,583 | 35,118 | 38,531 | 38,531 | 0 | 5:00 PM | 6,597 | 806 | 85.2 | 8.18 | 4:05 PM | 331 | 0.41 |
| 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Downtown | 67,022 | 88,212 | 36,536 | 30,487 | 28,281 | 28,281 | 144,533 | 5:00 PM | 8,036 | 851 | 78.8 | 9.45 | 5:11 PM | 360 | 0.42 |
| Lexington Av/63 St (![M](/src/mta_od_data/bullets/M.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Uptown & Queens | 66,139 | 86,674 | 46,349 | 19,790 | 48,242 | 42,243 | 91,767 | 5:00 PM | 8,338 | 1,070 | 61.8 | 7.79 | 4:44 PM | 720 | 0.67 |
| 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Uptown | 65,760 | 86,973 | 32,491 | 33,269 | 27,170 | 27,170 | 136,667 | 5:00 PM | 6,055 | 849 | 77.5 | 7.13 | 9:22 AM | 297 | 0.35 |
| Atlantic Av (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)), SB | 65,713 | 81,482 | 40,366 | 25,347 | 50,288 | 37,808 | 74,046 | 5:00 PM | 8,172 | 1,118 | 58.8 | 7.31 | 4:56 PM | 587 | 0.53 |
| 72 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown | 64,796 | 83,727 | 22,922 | 41,874 | 31,273 | 16,419 | 129,294 | 5:00 PM | 6,558 | 590 | 109.9 | 11.12 | 4:35 PM | 385 | 0.65 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown | 64,271 | 82,754 | 22,725 | 41,547 | 48,237 | 37,331 | 110,057 | 8:00 AM | 7,260 | 1,011 | 63.6 | 7.18 | 8:58 AM | 632 | 0.62 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![E](/src/mta_od_data/bullets/E.svg)), Outbound | 63,370 | 82,013 | 40,898 | 22,472 | 46,481 | 36,453 | 116,365 | 5:00 PM | 7,402 | 997 | 63.5 | 7.42 | 4:42 PM | 489 | 0.49 |
| 14 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown | 62,563 | 81,474 | 37,948 | 24,614 | 45,266 | 37,013 | 105,219 | 5:00 PM | 6,849 | 818 | 76.4 | 8.37 | 5:59 PM | 319 | 0.39 |
| W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Uptown | 62,540 | 80,210 | 36,252 | 26,288 | 37,719 | 36,504 | 119,806 | 8:00 AM | 6,160 | 883 | 70.9 | 6.98 | 4:36 PM | 281 | 0.32 |
| Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 62,456 | 81,915 | 27,572 | 34,884 | 44,523 | 44,523 | 121,929 | 5:00 PM | 5,828 | 976 | 64.0 | 5.97 | 9:02 AM | 397 | 0.41 |
| Bedford Av (![L](/src/mta_od_data/bullets/L.svg)) | 61,850 | 55,960 | 30,147 | 31,703 | 0 | 0 | 159,392 | 6:00 PM | 6,133 | 914 | 67.7 | 6.71 | 5:20 PM | 262 | 0.29 |
| Atlantic Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan & Outbound | 61,440 | 80,202 | 33,516 | 27,924 | 44,672 | 44,671 | 70,901 | 8:00 AM | 6,031 | 819 | 75.0 | 7.36 | 7:32 AM | 352 | 0.43 |
| Queensboro Plaza (![7](/src/mta_od_data/bullets/7.svg)), Outbound & Astoria | 61,043 | 72,306 | 31,679 | 29,365 | 48,455 | 29,694 | 112,373 | 5:00 PM | 8,262 | 1,024 | 59.6 | 8.07 | 3:54 PM | 532 | 0.52 |
| 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Uptown | 60,590 | 82,685 | 28,801 | 31,789 | 8,376 | 8,244 | 137,370 | 8:00 AM | 6,234 | 848 | 71.4 | 7.35 | 9:02 AM | 428 | 0.50 |
| Court Sq (![G](/src/mta_od_data/bullets/G.svg)) | 58,121 | 67,207 | 29,394 | 28,727 | 51,515 | 51,515 | 0 | 5:00 PM | 5,325 | 1,310 | 44.4 | 4.07 | 8:42 AM | 777 | 0.59 |
| 74 St-Broadway (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 57,777 | 66,350 | 11,302 | 46,475 | 49,427 | 49,427 | 53,536 | 7:00 AM | 5,902 | 964 | 59.9 | 6.12 | 7:17 AM | 598 | 0.62 |
| Fulton St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Downtown | 57,183 | 79,744 | 10,102 | 47,081 | 25,273 | 25,273 | 58,245 | 8:00 AM | 5,658 | 743 | 77.0 | 7.61 | 5:50 PM | 439 | 0.59 |
| 51 St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 56,394 | 75,915 | 33,643 | 22,752 | 29,560 | 29,560 | 53,674 | 5:00 PM | 5,517 | 583 | 96.7 | 9.46 | 4:23 PM | 219 | 0.38 |
| 51 St (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 55,550 | 74,829 | 25,958 | 29,593 | 29,112 | 29,112 | 58,829 | 5:00 PM | 5,657 | 585 | 95.0 | 9.67 | 3:42 PM | 318 | 0.54 |
| 34 St-Penn Station (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown & Downtown | 55,308 | 71,696 | 28,150 | 27,158 | 1,379 | 1,379 | 84,187 | 5:00 PM | 7,140 | 1,607 | 34.4 | 4.44 | 5:21 PM | 341 | 0.21 |
| 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) | 54,662 | 68,073 | 27,228 | 27,434 | 996 | 498 | 71,432 | 8:00 AM | 5,478 | 1,423 | 38.4 | 3.85 | 5:19 PM | 599 | 0.42 |
| 74 St-Broadway (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 54,526 | 62,968 | 40,927 | 13,600 | 45,507 | 45,462 | 69,014 | 5:00 PM | 6,830 | 830 | 65.7 | 8.23 | 4:49 PM | 435 | 0.52 |
| 59 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Downtown ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 54,470 | 72,886 | 30,019 | 24,451 | 34,275 | 34,275 | 93,369 | 5:00 PM | 5,250 | 510 | 106.7 | 10.28 | 5:35 PM | 274 | 0.54 |
| Chambers St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown | 54,228 | 71,530 | 29,369 | 24,859 | 37,859 | 21,195 | 81,657 | 5:00 PM | 7,098 | 824 | 65.8 | 8.61 | 5:32 PM | 384 | 0.47 |
| W 4 St-Wash Sq (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown | 54,196 | 71,201 | 25,641 | 28,555 | 38,553 | 36,827 | 71,187 | 5:00 PM | 5,081 | 883 | 61.4 | 5.76 | 5:55 PM | 289 | 0.33 |
| 5 Av (![7](/src/mta_od_data/bullets/7.svg)) | 53,433 | 66,590 | 25,813 | 27,620 | 25,529 | 25,529 | 137,369 | 5:00 PM | 5,792 | 988 | 54.1 | 5.86 | 9:11 AM | 218 | 0.22 |
| Fulton St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Uptown | 52,485 | 73,001 | 42,803 | 9,682 | 19,696 | 19,696 | 69,670 | 5:00 PM | 6,167 | 771 | 68.1 | 8.00 | 6:47 PM | 388 | 0.50 |
| Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) | 52,446 | 68,524 | 25,607 | 26,839 | 39,236 | 39,236 | 27,330 | 5:00 PM | 5,568 | 1,119 | 46.9 | 4.98 | 7:55 AM | 448 | 0.40 |
| 14 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Downtown | 51,692 | 67,443 | 20,114 | 31,578 | 34,266 | 28,225 | 105,369 | 8:00 AM | 4,966 | 820 | 63.1 | 6.06 | 6:17 PM | 280 | 0.34 |
| Grand Central-42 St (![S](/src/mta_od_data/bullets/S.svg)) | 50,993 | 68,441 | 31,587 | 19,406 | 16,810 | 16,806 | 0 | 5:00 PM | 5,781 | 1,958 | 26.0 | 2.95 | 5:40 PM | 360 | 0.18 |
| Times Sq-42 St (![S](/src/mta_od_data/bullets/S.svg)) | 50,993 | 68,441 | 19,406 | 31,587 | 32,989 | 32,989 | 0 | 5:00 PM | 5,958 | 823 | 62.0 | 7.24 | 5:56 PM | 443 | 0.54 |
| 34 St-Hudson Yards (![7](/src/mta_od_data/bullets/7.svg)) | 50,523 | 42,806 | 25,021 | 25,502 | 0 | 0 | 0 | 5:00 PM | 5,976 | 1,910 | 26.5 | 3.13 | 3:51 PM | 274 | 0.14 |
| W 4 St-Wash Sq (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown | 50,490 | 64,948 | 23,647 | 26,843 | 34,684 | 34,600 | 76,903 | 5:00 PM | 5,411 | 883 | 57.2 | 6.13 | 6:10 PM | 278 | 0.32 |
| 59 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Uptown ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 50,227 | 67,403 | 22,398 | 27,829 | 28,758 | 28,758 | 87,992 | 5:00 PM | 5,771 | 512 | 98.1 | 11.27 | 6:12 PM | 332 | 0.65 |
| DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 50,206 | 64,013 | 26,851 | 23,355 | 30,711 | 16,529 | 93,323 | 8:00 AM | 7,689 | 845 | 59.4 | 9.10 | 8:43 AM | 677 | 0.80 |
| 14 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown | 49,443 | 59,444 | 14,921 | 34,523 | 22,253 | 21,317 | 88,826 | 5:00 PM | 4,993 | 968 | 51.1 | 5.16 | 5:57 PM | 325 | 0.34 |
| 72 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Downtown | 49,413 | 63,228 | 33,531 | 15,883 | 16,043 | 8,804 | 136,656 | 8:00 AM | 6,023 | 735 | 67.2 | 8.19 | 4:05 PM | 216 | 0.29 |
| Myrtle-Wyckoff Avs (![L](/src/mta_od_data/bullets/L.svg)) | 49,254 | 54,744 | 25,009 | 24,246 | 17,273 | 17,273 | 58,990 | 5:00 PM | 4,215 | 925 | 53.2 | 4.56 | 4:49 PM | 303 | 0.33 |
| DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)), SB | 49,064 | 62,631 | 22,656 | 26,409 | 29,096 | 15,722 | 91,673 | 6:00 PM | 6,100 | 852 | 57.6 | 7.16 | 6:50 PM | 526 | 0.62 |
| Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Downtown | 48,326 | 59,136 | 29,749 | 18,577 | 23,132 | 23,060 | 130,672 | 5:00 PM | 5,456 | 1,142 | 42.3 | 4.78 | 6:02 PM | 311 | 0.27 |
| Chambers St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 48,009 | 71,716 | 22,946 | 25,063 | 8,670 | 8,670 | 132,317 | 5:00 PM | 5,143 | 943 | 50.9 | 5.45 | 8:44 AM | 259 | 0.27 |
| Chambers St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Downtown | 47,806 | 63,448 | 21,101 | 26,705 | 31,383 | 17,957 | 78,161 | 8:00 AM | 7,227 | 820 | 58.3 | 8.82 | 8:34 AM | 505 | 0.62 |
| Fulton St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 46,221 | 65,742 | 23,893 | 22,328 | 16,057 | 16,057 | 90,972 | 5:00 PM | 4,543 | 798 | 57.9 | 5.69 | 9:09 AM | 218 | 0.27 |
| Sutphin Blvd-Archer Av-JFK Airport (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), ![E](/src/mta_od_data/bullets/E.svg) | 46,187 | 49,980 | 23,210 | 22,977 | 10,710 | 10,652 | 35,281 | 5:00 PM | 4,457 | 991 | 46.6 | 4.50 | 5:18 PM | 419 | 0.42 |
| Hoyt-Schermerhorn Sts (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![G](/src/mta_od_data/bullets/G.svg)), NB G & Queens | 45,050 | 55,765 | 24,162 | 20,888 | 33,512 | 21,858 | 90,254 | 5:00 PM | 5,538 | 1,303 | 34.6 | 4.25 | 4:30 PM | 556 | 0.43 |
| 14 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown | 45,003 | 53,870 | 31,917 | 13,086 | 19,138 | 18,687 | 83,741 | 5:00 PM | 4,368 | 970 | 46.4 | 4.50 | 3:06 PM | 206 | 0.21 |
| 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 44,760 | 57,277 | 22,241 | 22,519 | 15,581 | 9,217 | 99,279 | 8:00 AM | 4,594 | 1,134 | 39.5 | 4.05 | 8:51 AM | 362 | 0.32 |
| 34 St-Penn Station (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown | 44,183 | 56,177 | 27,826 | 16,357 | 952 | 952 | 48,806 | 5:00 PM | 3,896 | 739 | 59.8 | 5.27 | 6:01 PM | 289 | 0.39 |
| Hoyt-Schermerhorn Sts (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![G](/src/mta_od_data/bullets/G.svg)), Manhattan & SB G | 43,522 | 54,287 | 19,987 | 23,535 | 33,623 | 21,913 | 92,840 | 8:00 AM | 5,647 | 1,332 | 32.7 | 4.24 | 8:56 AM | 420 | 0.32 |
| 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) | 42,580 | 55,731 | 21,510 | 21,070 | 55 | 28 | 30,473 | 8:00 AM | 4,730 | 1,425 | 29.9 | 3.32 | 5:37 PM | 563 | 0.39 |
| 34 St-Penn Station (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown | 42,064 | 53,261 | 16,620 | 25,444 | 437 | 437 | 49,635 | 5:00 PM | 3,567 | 741 | 56.8 | 4.81 | 6:04 PM | 299 | 0.40 |
| Park Pl (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 41,892 | 61,252 | 21,180 | 20,713 | 9,797 | 9,792 | 111,217 | 5:00 PM | 4,747 | 882 | 47.5 | 5.38 | 9:04 AM | 237 | 0.27 |
| 59 St-Columbus Circle (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 41,794 | 55,451 | 20,459 | 21,336 | 19,917 | 19,917 | 56,014 | 5:00 PM | 3,965 | 658 | 63.5 | 6.02 | 5:12 PM | 216 | 0.33 |
| 59 St-Columbus Circle (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 40,928 | 54,245 | 18,487 | 22,440 | 15,411 | 15,411 | 62,790 | 5:00 PM | 4,003 | 769 | 53.2 | 5.20 | 5:13 PM | 227 | 0.30 |
| 86 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Downtown ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 40,556 | 50,342 | 26,712 | 13,844 | 11,639 | 11,639 | 91,108 | 8:00 AM | 4,507 | 611 | 66.4 | 7.37 | 5:29 PM | 305 | 0.50 |
| 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 39,967 | 51,109 | 19,056 | 20,910 | 8,000 | 5,427 | 89,405 | 5:00 PM | 4,567 | 1,130 | 35.4 | 4.04 | 5:44 PM | 332 | 0.29 |
| 36 St (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 39,407 | 46,200 | 23,351 | 16,057 | 25,794 | 13,845 | 86,260 | 8:00 AM | 4,682 | 810 | 48.6 | 5.78 | 7:17 AM | 365 | 0.45 |
| 86 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Uptown ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 39,191 | 48,080 | 10,282 | 28,908 | 9,923 | 9,923 | 81,482 | 5:00 PM | 4,246 | 607 | 64.5 | 6.99 | 7:05 PM | 330 | 0.54 |
| Forest Hills-71 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 39,164 | 51,406 | 29,024 | 10,140 | 15,968 | 9,574 | 84,966 | 8:00 AM | 4,912 | 822 | 47.6 | 5.97 | 8:31 AM | 210 | 0.26 |
| 125 St (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)), Uptown | 39,031 | 54,659 | 14,864 | 24,167 | 17,536 | 9,787 | 82,811 | 5:00 PM | 4,451 | 845 | 46.2 | 5.27 | 5:35 PM | 330 | 0.39 |
| Franklin Av-Medgar Evers College (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 38,756 | 52,106 | 20,419 | 18,337 | 26,832 | 16,697 | 65,695 | 8:00 AM | 6,275 | 685 | 56.6 | 9.16 | 8:34 AM | 598 | 0.87 |
| Queens Plaza (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 38,308 | 45,903 | 22,006 | 16,302 | 23,127 | 11,849 | 128,828 | 8:00 AM | 6,265 | 1,374 | 27.9 | 4.56 | 9:44 AM | 454 | 0.33 |
| Forest Hills-71 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 36,534 | 47,950 | 8,906 | 27,628 | 13,750 | 8,465 | 76,281 | 5:00 PM | 4,210 | 851 | 42.9 | 4.95 | 4:07 PM | 245 | 0.29 |
| Jamaica Center-Parsons/Archer (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), ![E](/src/mta_od_data/bullets/E.svg) | 35,427 | 50,140 | 21,563 | 13,864 | 4,985 | 4,985 | 0 | 7:00 AM | 3,270 | 1,458 | 24.3 | 2.24 | 7:56 AM | 330 | 0.23 |
| 59 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Downtown ![6](/src/mta_od_data/bullets/6.svg) | 33,609 | 43,203 | 12,156 | 21,453 | 26,129 | 26,129 | 64,270 | 5:00 PM | 3,524 | 605 | 55.5 | 5.82 | 3:38 PM | 218 | 0.36 |
| Brooklyn Bridge-City Hall (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Uptown | 33,131 | 46,846 | 24,934 | 8,196 | 12,351 | 8,180 | 104,277 | 5:00 PM | 3,535 | 568 | 58.4 | 6.23 | 5:49 AM | 213 | 0.37 |
| Wall St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 32,261 | 52,937 | 15,767 | 16,494 | 0 | 0 | 81,453 | 5:00 PM | 3,811 | 454 | 71.1 | 8.40 | 5:58 PM | 291 | 0.64 |
| Bleecker St (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 31,729 | 39,665 | 26,575 | 5,154 | 19,016 | 19,016 | 23,681 | 5:00 PM | 2,793 | 588 | 54.0 | 4.75 | 8:53 AM | 177 | 0.30 |
| Franklin Av-Medgar Evers College (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Outbound | 31,659 | 42,731 | 14,543 | 17,115 | 19,861 | 13,087 | 63,294 | 6:00 PM | 3,756 | 690 | 45.9 | 5.45 | 6:11 PM | 417 | 0.60 |
| 36 St (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)), SB | 31,354 | 36,424 | 11,927 | 19,428 | 17,813 | 9,854 | 86,200 | 5:00 PM | 4,320 | 862 | 36.4 | 5.01 | 4:30 PM | 370 | 0.43 |
| 14 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Uptown | 31,107 | 38,741 | 15,354 | 15,752 | 18,824 | 18,824 | 59,773 | 5:00 PM | 2,697 | 613 | 50.8 | 4.40 | 4:18 PM | 137 | 0.22 |
| 149 St-Hostos (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 30,994 | 46,198 | 15,690 | 15,304 | 26,550 | 20,430 | 49,464 | 5:00 PM | 3,668 | 487 | 63.6 | 7.53 | 5:00 PM | 491 | 1.01 |
| Delancey St-Essex St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Brooklyn | 30,754 | 39,258 | 17,017 | 13,737 | 18,388 | 13,295 | 31,562 | 5:00 PM | 4,204 | 808 | 38.1 | 5.20 | 5:36 PM | 468 | 0.58 |
| 125 St (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)), Downtown | 30,695 | 42,991 | 20,037 | 10,658 | 9,763 | 5,900 | 94,753 | 8:00 AM | 3,494 | 853 | 36.0 | 4.10 | 7:47 AM | 378 | 0.44 |
| Kew Gardens-Union Tpke (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 30,682 | 42,359 | 22,061 | 8,622 | 11,409 | 6,378 | 71,072 | 8:00 AM | 4,443 | 833 | 36.8 | 5.33 | 6:15 AM | 214 | 0.26 |
| Bleecker St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 30,643 | 37,716 | 4,765 | 25,878 | 18,058 | 18,058 | 19,031 | 5:00 PM | 3,396 | 578 | 53.0 | 5.88 | 5:49 PM | 210 | 0.36 |
| 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) | 30,473 | 41,213 | 15,504 | 14,970 | 2 | 1 | 0 | 8:00 AM | 3,374 | 1,426 | 21.4 | 2.37 | 7:46 AM | 321 | 0.22 |
| Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Uptown | 30,305 | 39,206 | 17,743 | 12,562 | 8,570 | 8,386 | 69,733 | 5:00 PM | 2,787 | 731 | 41.5 | 3.82 | 9:26 AM | 183 | 0.25 |
| Broadway Junction (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 30,198 | 41,625 | 20,605 | 9,593 | 26,545 | 24,931 | 37,427 | 7:00 AM | 4,185 | 1,247 | 24.2 | 3.36 | 7:27 AM | 291 | 0.23 |
| Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Downtown | 30,023 | 39,022 | 11,074 | 18,949 | 7,855 | 7,855 | 79,989 | 5:00 PM | 3,330 | 727 | 41.3 | 4.58 | 4:10 PM | 259 | 0.36 |
| Broadway Junction (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Outbound | 29,317 | 40,047 | 8,483 | 20,834 | 25,723 | 24,616 | 35,141 | 5:00 PM | 3,649 | 1,164 | 25.2 | 3.14 | 4:36 PM | 324 | 0.28 |
| Crown Hts-Utica Av (![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 29,145 | 40,958 | 22,756 | 6,390 | 10,161 | 5,154 | 14,416 | 8:00 AM | 4,070 | 821 | 35.5 | 4.96 | 8:47 AM | 589 | 0.72 |
| 59 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Uptown ![6](/src/mta_od_data/bullets/6.svg) | 28,983 | 38,037 | 15,135 | 13,848 | 20,244 | 20,244 | 70,938 | 5:00 PM | 2,675 | 611 | 47.4 | 4.38 | 7:00 PM | 182 | 0.30 |
| 59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 28,508 | 33,073 | 16,325 | 12,183 | 17,192 | 10,331 | 44,001 | 7:00 AM | 4,088 | 849 | 33.6 | 4.82 | 8:37 AM | 456 | 0.54 |
| Court Sq-23 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Outbound | 28,192 | 34,086 | 11,149 | 17,043 | 16,077 | 16,077 | 99,514 | 5:00 PM | 4,041 | 893 | 31.6 | 4.52 | 5:25 PM | 339 | 0.38 |
| Court Sq-23 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 28,156 | 33,916 | 16,347 | 11,809 | 15,772 | 15,772 | 113,758 | 8:00 AM | 3,969 | 904 | 31.1 | 4.39 | 9:13 AM | 244 | 0.27 |
| Brooklyn Bridge-City Hall (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Downtown | 28,058 | 39,904 | 6,425 | 21,632 | 8,308 | 5,732 | 98,901 | 8:00 AM | 2,896 | 555 | 50.6 | 5.22 | 9:01 AM | 151 | 0.27 |
| Lorimer St (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 27,807 | 30,385 | 17,911 | 9,896 | 17,575 | 17,575 | 70,731 | 8:00 AM | 3,517 | 610 | 45.6 | 5.76 | 8:19 AM | 198 | 0.32 |
| 57 St (![M](/src/mta_od_data/bullets/M.svg)) | 27,727 | 33,450 | 13,436 | 14,291 | 545 | 273 | 105,220 | 5:00 PM | 2,638 | 1,543 | 18.0 | 1.71 | 5:30 PM | 173 | 0.11 |
| Lorimer St (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 27,577 | 30,159 | 10,288 | 17,289 | 16,819 | 16,819 | 67,792 | 5:00 PM | 3,430 | 765 | 36.0 | 4.48 | 4:39 PM | 227 | 0.30 |
| Flushing-Main St (![7](/src/mta_od_data/bullets/7.svg)), ![7X](/src/mta_od_data/bullets/7X.svg) | 26,964 | 32,738 | 10,228 | 16,736 | 0 | 0 | 0 | 5:00 PM | 4,831 | 556 | 48.5 | 8.69 | 5:34 PM | 574 | 1.03 |
| Queens Plaza (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 26,880 | 31,274 | 10,496 | 16,384 | 11,685 | 6,128 | 111,500 | 5:00 PM | 3,552 | 1,331 | 20.2 | 2.67 | 5:47 PM | 313 | 0.23 |
| Atlantic Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 26,868 | 35,147 | 14,653 | 12,215 | 21,648 | 21,648 | 25,548 | 8:00 AM | 3,202 | 854 | 31.5 | 3.75 | 7:32 AM | 237 | 0.28 |
| South Ferry (![1](/src/mta_od_data/bullets/1.svg)) | 26,778 | 39,598 | 13,984 | 12,794 | 3,619 | 3,619 | 0 | 5:00 PM | 2,911 | 568 | 47.2 | 5.13 | 5:06 PM | 224 | 0.39 |
| 145 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Downtown | 26,282 | 38,264 | 12,741 | 13,541 | 17,085 | 15,031 | 34,726 | 8:00 AM | 3,759 | 1,488 | 17.7 | 2.53 | 7:43 AM | 516 | 0.35 |
| 14 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Downtown | 25,972 | 32,301 | 11,317 | 14,655 | 13,211 | 13,211 | 61,234 | 5:00 PM | 3,067 | 611 | 42.5 | 5.02 | 5:28 PM | 181 | 0.30 |
| Myrtle Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Manhattan | 25,895 | 34,439 | 14,885 | 11,011 | 15,487 | 8,368 | 31,060 | 8:00 AM | 4,958 | 649 | 39.9 | 7.64 | 9:10 AM | 413 | 0.64 |
| East Broadway (![F](/src/mta_od_data/bullets/F.svg)) | 25,812 | 30,701 | 12,663 | 13,149 | 0 | 0 | 103,460 | 5:00 PM | 2,328 | 1,092 | 23.6 | 2.13 | 5:50 PM | 157 | 0.14 |
| York St (![F](/src/mta_od_data/bullets/F.svg)) | 25,801 | 28,470 | 12,687 | 13,115 | 0 | 0 | 93,588 | 5:00 PM | 2,696 | 1,184 | 21.8 | 2.28 | 5:52 PM | 174 | 0.15 |
| 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 25,431 | 27,390 | 8,452 | 16,978 | 88 | 88 | 48,869 | 5:00 PM | 2,547 | 571 | 44.6 | 4.46 | 6:37 PM | 163 | 0.29 |
| 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 25,360 | 27,322 | 16,734 | 8,626 | 88 | 88 | 59,777 | 5:00 PM | 2,633 | 562 | 45.1 | 4.68 | 5:16 PM | 153 | 0.27 |
| 168 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 25,072 | 31,792 | 21,363 | 3,709 | 12,410 | 11,480 | 26,847 | 5:00 PM | 2,326 | 852 | 29.4 | 2.73 | 7:22 AM | 214 | 0.25 |
| 1 Av (![L](/src/mta_od_data/bullets/L.svg)), Brooklyn | 24,950 | 20,895 | 8,320 | 16,630 | 0 | 0 | 94,134 | 5:00 PM | 2,826 | 543 | 46.0 | 5.21 | 4:34 PM | 137 | 0.25 |
| Astoria-Ditmars Blvd (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 24,921 | 38,082 | 12,572 | 12,349 | 0 | 0 | 0 | 8:00 AM | 2,342 | 955 | 26.1 | 2.45 | 5:39 PM | 251 | 0.26 |
| Junction Blvd (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 24,896 | 25,370 | 20,619 | 4,277 | 2,562 | 1,625 | 75,912 | 7:00 AM | 3,864 | 784 | 31.8 | 4.93 | 7:52 AM | 310 | 0.40 |
| Atlantic Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Outbound | 24,770 | 32,390 | 13,460 | 11,309 | 19,132 | 19,132 | 28,797 | 5:00 PM | 3,199 | 763 | 32.5 | 4.19 | 5:57 PM | 246 | 0.32 |
| 145 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 24,690 | 35,015 | 14,301 | 10,389 | 15,202 | 14,021 | 41,623 | 8:00 AM | 2,900 | 1,472 | 16.8 | 1.97 | 8:03 AM | 327 | 0.22 |
| 23 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Uptown | 24,638 | 32,887 | 14,567 | 10,071 | 0 | 0 | 65,056 | 8:00 AM | 2,872 | 606 | 40.7 | 4.74 | 8:50 AM | 201 | 0.33 |
| 77 St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 24,567 | 28,698 | 19,319 | 5,248 | 26 | 26 | 55,565 | 4:00 PM | 2,595 | 564 | 43.6 | 4.60 | 3:24 PM | 153 | 0.27 |
| 161 St-Yankee Stadium (![4](/src/mta_od_data/bullets/4.svg)), NB | 24,563 | 35,044 | 6,841 | 17,722 | 13,302 | 13,302 | 40,813 | 6:00 PM | 2,603 | 624 | 39.4 | 4.17 | 6:02 PM | 281 | 0.45 |
| 5 Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Queens | 24,192 | 40,578 | 9,158 | 15,034 | 7,092 | 3,629 | 97,431 | 8:00 AM | 2,844 | 683 | 35.4 | 4.17 | 5:42 PM | 290 | 0.42 |
| Broadway Junction (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 24,167 | 31,883 | 14,983 | 9,184 | 22,145 | 22,145 | 13,602 | 7:00 AM | 2,594 | 1,124 | 21.5 | 2.31 | 7:27 AM | 146 | 0.13 |
| Court Sq (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 23,864 | 27,087 | 14,802 | 9,062 | 15,966 | 15,966 | 71,738 | 5:00 PM | 2,935 | 694 | 34.4 | 4.23 | 5:42 PM | 261 | 0.38 |
| 23 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Downtown | 23,705 | 31,494 | 9,350 | 14,355 | 0 | 0 | 66,538 | 5:00 PM | 2,998 | 636 | 37.3 | 4.72 | 5:37 PM | 198 | 0.31 |
| 23 St-Baruch College (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 23,543 | 33,569 | 13,481 | 10,062 | 0 | 0 | 53,150 | 5:00 PM | 2,377 | 610 | 38.6 | 3.89 | 4:34 PM | 94 | 0.15 |
| Junction Blvd (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 23,438 | 23,488 | 3,807 | 19,631 | 1,252 | 970 | 73,596 | 5:00 PM | 3,256 | 763 | 30.7 | 4.27 | 5:19 PM | 242 | 0.32 |
| 77 St (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 23,387 | 27,289 | 4,534 | 18,853 | 26 | 26 | 55,280 | 8:00 AM | 2,425 | 560 | 41.7 | 4.33 | 8:22 AM | 182 | 0.32 |
| Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 23,298 | 30,344 | 16,421 | 6,877 | 6,960 | 3,598 | 25,245 | 7:00 AM | 3,238 | 692 | 33.7 | 4.68 | 8:54 AM | 346 | 0.50 |
| 50 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 23,253 | 30,733 | 9,979 | 13,274 | 0 | 0 | 75,252 | 5:00 PM | 2,433 | 996 | 23.4 | 2.44 | 8:24 AM | 165 | 0.17 |
| 33 St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 23,226 | 32,593 | 9,539 | 13,687 | 0 | 0 | 64,913 | 8:00 AM | 2,586 | 565 | 41.1 | 4.58 | 8:59 AM | 170 | 0.30 |
| 23 St-Baruch College (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 23,211 | 33,147 | 9,646 | 13,565 | 0 | 0 | 57,860 | 8:00 AM | 2,292 | 612 | 37.9 | 3.74 | 9:01 AM | 158 | 0.26 |
| Court Sq (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 23,101 | 25,999 | 8,463 | 14,637 | 15,629 | 15,629 | 63,938 | 8:00 AM | 2,975 | 687 | 33.6 | 4.33 | 5:46 AM | 231 | 0.34 |
| Broadway Junction (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Manhattan | 22,942 | 31,141 | 7,365 | 15,576 | 21,806 | 21,806 | 11,051 | 7:00 AM | 2,495 | 687 | 33.4 | 3.63 | 5:33 AM | 219 | 0.32 |
| 33 St (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 22,893 | 32,195 | 13,577 | 9,316 | 0 | 0 | 60,404 | 5:00 PM | 2,585 | 564 | 40.6 | 4.58 | 5:44 PM | 103 | 0.18 |
| 1 Av (![L](/src/mta_od_data/bullets/L.svg)), West Side | 22,731 | 19,117 | 15,184 | 7,547 | 0 | 0 | 96,911 | 8:00 AM | 2,825 | 544 | 41.8 | 5.19 | 8:34 AM | 88 | 0.16 |
| 168 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 22,671 | 28,674 | 3,593 | 19,078 | 10,132 | 10,021 | 25,785 | 8:00 AM | 1,962 | 853 | 26.6 | 2.30 | 8:37 AM | 177 | 0.21 |
| Mets-Willets Point (![7](/src/mta_od_data/bullets/7.svg)), Outbound & Manhattan | 22,622 | 22,768 | 7,298 | 15,325 | 13,223 | 6,832 | 50,988 | 2:00 PM | 3,566 | 1,292 | 17.5 | 2.76 | 5:40 PM | 326 | 0.25 |
| 68 St-Hunter College (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 22,596 | 27,633 | 16,718 | 5,878 | 131 | 131 | 69,005 | 5:00 PM | 2,269 | 512 | 44.1 | 4.43 | 6:02 PM | 139 | 0.27 |
| 34 St-Penn Station (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown | 22,397 | 32,369 | 16,134 | 6,263 | 2,821 | 2,821 | 46,268 | 5:00 PM | 2,237 | 497 | 45.0 | 4.50 | 8:57 AM | 150 | 0.30 |
| Nevins St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Outbound | 22,218 | 29,940 | 10,349 | 11,869 | 14,440 | 7,358 | 72,399 | 6:00 PM | 2,640 | 814 | 27.3 | 3.25 | 4:54 PM | 234 | 0.29 |
| Canarsie-Rockaway Pkwy (![L](/src/mta_od_data/bullets/L.svg)) | 22,216 | 31,802 | 11,699 | 10,517 | 12 | 6 | 0 | 7:00 AM | 2,233 | 1,431 | 15.5 | 1.56 | 7:13 AM | 211 | 0.15 |
| Broadway Junction (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 22,163 | 29,304 | 8,858 | 13,304 | 20,184 | 20,168 | 12,774 | 5:00 PM | 2,293 | 636 | 34.9 | 3.61 | 4:30 PM | 167 | 0.26 |
| 149 St-Hostos (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 22,143 | 33,038 | 9,838 | 12,305 | 17,671 | 17,384 | 57,516 | 8:00 AM | 1,981 | 524 | 42.2 | 3.78 | 2:57 PM | 232 | 0.44 |
| Jamaica Center-Parsons/Archer (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 22,045 | 31,642 | 8,292 | 13,752 | 4,985 | 4,985 | 0 | 6:00 PM | 2,115 | 1,456 | 15.1 | 1.45 | 6:30 AM | 271 | 0.19 |
| Crown Hts-Utica Av (![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg)), Outbound | 22,011 | 30,843 | 3,579 | 18,432 | 4,927 | 2,537 | 15,295 | 4:00 PM | 2,982 | 807 | 27.3 | 3.69 | 4:09 PM | 358 | 0.44 |
| 161 St-Yankee Stadium (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 21,955 | 31,034 | 15,436 | 6,519 | 11,227 | 11,227 | 44,239 | 7:00 AM | 1,864 | 773 | 28.4 | 2.41 | 10:24 PM | 156 | 0.20 |
| Metropolitan Av (![G](/src/mta_od_data/bullets/G.svg)), Queens | 21,861 | 24,109 | 10,475 | 11,386 | 17,284 | 17,284 | 19,745 | 8:00 AM | 1,949 | 756 | 28.9 | 2.58 | 8:57 AM | 176 | 0.23 |
| Sutphin Blvd-Archer Av-JFK Airport (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 21,793 | 25,775 | 13,776 | 8,016 | 10,594 | 10,593 | 19,327 | 5:00 PM | 2,467 | 978 | 22.3 | 2.52 | 6:49 AM | 269 | 0.28 |
| 68 St-Hunter College (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 21,739 | 26,498 | 4,900 | 16,840 | 131 | 131 | 69,233 | 8:00 AM | 2,482 | 511 | 42.5 | 4.86 | 8:31 AM | 182 | 0.36 |
| Metropolitan Av (![G](/src/mta_od_data/bullets/G.svg)), SB | 21,645 | 23,928 | 10,457 | 11,188 | 17,110 | 17,110 | 19,308 | 6:00 PM | 2,174 | 826 | 26.2 | 2.63 | 5:38 PM | 174 | 0.21 |
| 86 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Downtown ![6](/src/mta_od_data/bullets/6.svg) | 21,581 | 27,448 | 13,980 | 7,601 | 12,049 | 12,049 | 46,833 | 8:00 AM | 3,199 | 513 | 42.1 | 6.24 | 8:29 AM | 227 | 0.44 |
| Delancey St-Essex St (![F](/src/mta_od_data/bullets/F.svg)), Brooklyn | 21,493 | 25,418 | 7,497 | 13,996 | 7,229 | 7,229 | 51,979 | 5:00 PM | 2,253 | 1,002 | 21.4 | 2.25 | 6:17 PM | 271 | 0.27 |
| Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Brooklyn | 21,401 | 28,049 | 7,486 | 13,915 | 0 | 0 | 50,336 | 5:00 PM | 2,256 | 688 | 31.1 | 3.28 | 5:56 PM | 219 | 0.32 |
| 50 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 21,291 | 28,380 | 12,118 | 9,173 | 0 | 0 | 67,299 | 5:00 PM | 2,446 | 1,084 | 19.6 | 2.26 | 8:14 AM | 119 | 0.11 |
| Delancey St-Essex St (![F](/src/mta_od_data/bullets/F.svg)), Uptown | 21,043 | 24,628 | 12,281 | 8,763 | 6,654 | 6,654 | 52,778 | 6:00 PM | 1,738 | 1,414 | 14.9 | 1.23 | 8:38 AM | 151 | 0.11 |
| 3 Av-149 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 20,907 | 31,134 | 15,199 | 5,708 | 5,489 | 2,786 | 54,622 | 7:00 AM | 3,850 | 556 | 37.6 | 6.93 | 8:15 AM | 278 | 0.50 |
| Broadway Junction (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Outbound | 20,899 | 28,514 | 14,571 | 6,328 | 19,848 | 19,836 | 11,086 | 5:00 PM | 2,502 | 750 | 27.9 | 3.33 | 5:23 PM | 234 | 0.31 |
| 161 St-Yankee Stadium (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), NB | 20,857 | 30,531 | 7,722 | 13,135 | 13,135 | 13,135 | 24,145 | 5:00 PM | 2,041 | 1,277 | 16.3 | 1.60 | 5:59 PM | 306 | 0.24 |
| Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Uptown | 20,826 | 27,314 | 13,082 | 7,744 | 385 | 192 | 51,208 | 8:00 AM | 1,935 | 684 | 30.5 | 2.83 | 9:28 AM | 145 | 0.21 |
| Kew Gardens-Union Tpke (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Jamaica | 20,810 | 29,580 | 3,721 | 17,089 | 2,350 | 1,848 | 66,095 | 5:00 PM | 2,478 | 857 | 24.3 | 2.89 | 4:39 PM | 246 | 0.29 |
| Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), SB | 20,796 | 26,935 | 5,790 | 15,006 | 4,725 | 2,480 | 25,445 | 5:00 PM | 2,503 | 837 | 24.9 | 2.99 | 5:50 PM | 395 | 0.47 |
| 34 St-Penn Station (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Downtown | 20,280 | 29,331 | 6,226 | 14,054 | 263 | 263 | 50,732 | 5:00 PM | 2,354 | 497 | 40.8 | 4.74 | 5:33 PM | 257 | 0.52 |
| 59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)), SB | 19,795 | 22,194 | 8,052 | 11,743 | 8,866 | 6,168 | 46,293 | 6:00 PM | 2,688 | 848 | 23.3 | 3.17 | 5:09 PM | 509 | 0.60 |
| 161 St-Yankee Stadium (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 19,762 | 28,578 | 13,703 | 6,060 | 11,394 | 11,394 | 25,572 | 8:00 AM | 1,705 | 1,260 | 15.7 | 1.35 | 7:57 AM | 262 | 0.21 |
| 86 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Uptown ![6](/src/mta_od_data/bullets/6.svg) | 19,720 | 24,716 | 8,998 | 10,722 | 9,535 | 9,535 | 49,091 | 5:00 PM | 2,271 | 515 | 38.3 | 4.41 | 6:49 PM | 159 | 0.31 |
| 86 St (![R](/src/mta_od_data/bullets/R.svg)) | 19,682 | 23,964 | 10,151 | 9,531 | 0 | 0 | 8,795 | 5:00 PM | 1,984 | 849 | 23.2 | 2.34 | 5:00 PM | 247 | 0.29 |
| Bowling Green (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Uptown | 19,658 | 30,830 | 14,825 | 4,833 | 115 | 58 | 54,277 | 5:00 PM | 2,399 | 1,154 | 17.0 | 2.08 | 6:45 PM | 140 | 0.12 |
| World Trade Center (![E](/src/mta_od_data/bullets/E.svg)) | 19,556 | 28,631 | 10,306 | 9,250 | 4,982 | 4,982 | 0 | 5:00 PM | 2,217 | 812 | 24.1 | 2.73 | 8:30 AM | 166 | 0.20 |
| 149 St-Hostos (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 19,521 | 29,036 | 9,007 | 10,513 | 14,555 | 14,555 | 49,162 | 8:00 AM | 1,685 | 842 | 23.2 | 2.00 | 8:32 AM | 139 | 0.17 |
| High St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 19,469 | 24,900 | 9,599 | 9,870 | 4 | 2 | 168,052 | 5:00 PM | 2,020 | 791 | 24.6 | 2.55 | 5:55 PM | 116 | 0.15 |
| Bowling Green (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Downtown | 19,177 | 30,136 | 4,491 | 14,687 | 0 | 0 | 43,160 | 8:00 AM | 2,290 | 1,013 | 18.9 | 2.26 | 5:53 PM | 156 | 0.15 |
| Canal St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown | 19,078 | 28,166 | 12,034 | 7,045 | 3,612 | 1,836 | 82,078 | 5:00 PM | 2,058 | 1,265 | 15.1 | 1.63 | 9:28 AM | 143 | 0.11 |
| 66 St-Lincoln Center (![1](/src/mta_od_data/bullets/1.svg)) | 18,551 | 26,331 | 12,947 | 5,604 | 4 | 4 | 64,402 | 3:00 PM | 1,779 | 822 | 22.6 | 2.17 | 3:11 PM | 131 | 0.16 |
| Prospect Park (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![S](/src/mta_od_data/bullets/S.svg)), NB & SB | 18,474 | 24,744 | 10,653 | 7,822 | 9,364 | 6,138 | 67,253 | 8:00 AM | 2,237 | 1,022 | 18.1 | 2.19 | 8:08 AM | 178 | 0.17 |
| Delancey St-Essex St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Inbound | 18,375 | 22,043 | 8,363 | 10,012 | 6,442 | 6,431 | 42,174 | 8:00 AM | 2,242 | 907 | 20.3 | 2.47 | 9:38 AM | 204 | 0.23 |
| 23 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown | 18,342 | 25,856 | 7,855 | 10,487 | 13 | 13 | 55,768 | 5:00 PM | 1,754 | 671 | 27.3 | 2.61 | 6:21 PM | 92 | 0.14 |
| 23 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown | 18,232 | 25,708 | 10,203 | 8,029 | 13 | 13 | 58,582 | 5:00 PM | 1,718 | 671 | 27.2 | 2.56 | 6:20 PM | 101 | 0.15 |
| 23 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 18,017 | 27,672 | 10,486 | 7,531 | 0 | 0 | 35,877 | 5:00 PM | 2,085 | 676 | 26.7 | 3.08 | 4:25 PM | 132 | 0.20 |
| 103 St-Corona Plaza (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 17,944 | 19,757 | 16,347 | 1,597 | 0 | 0 | 53,535 | 7:00 AM | 2,550 | 640 | 28.0 | 3.98 | 5:14 AM | 252 | 0.39 |
| 4 Av-9 St (![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 17,940 | 21,779 | 8,350 | 9,590 | 12,764 | 12,764 | 33,329 | 8:00 AM | 1,861 | 652 | 27.5 | 2.86 | 7:54 AM | 178 | 0.27 |
| 4 Av-9 St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), NB | 17,845 | 21,556 | 12,390 | 5,455 | 12,178 | 12,178 | 32,842 | 8:00 AM | 1,995 | 1,053 | 16.9 | 1.89 | 8:13 AM | 140 | 0.13 |
| 66 St-Lincoln Center (![1](/src/mta_od_data/bullets/1.svg)), Uptown, platform unknown | 17,760 | 25,203 | 4,909 | 12,851 | 4 | 4 | 68,427 | 5:00 PM | 1,695 | | | | 7:42 AM | 178 | |
| Canal St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown | 17,740 | 26,251 | 5,885 | 11,855 | 1,891 | 975 | 82,105 | 5:00 PM | 1,880 | 1,271 | 14.0 | 1.48 | 5:28 PM | 114 | 0.09 |
| 149 St-Hostos (![4](/src/mta_od_data/bullets/4.svg)), NB | 17,553 | 26,124 | 10,610 | 6,943 | 12,784 | 12,784 | 47,925 | 4:00 PM | 1,878 | 829 | 21.2 | 2.27 | 4:41 PM | 241 | 0.29 |
| 5 Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Downtown | 17,302 | 31,560 | 11,173 | 6,129 | 166 | 166 | 105,347 | 5:00 PM | 2,872 | 680 | 25.4 | 4.22 | 5:25 PM | 177 | 0.26 |
| Borough Hall (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 17,179 | 25,715 | 8,970 | 8,210 | 3,026 | 3,026 | 50,140 | 8:00 AM | 2,655 | 780 | 22.0 | 3.40 | 8:24 AM | 252 | 0.32 |
| 61 St-Woodside (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 17,153 | 21,540 | 11,526 | 5,627 | 2,246 | 2,246 | 72,353 | 8:00 AM | 2,107 | 761 | 22.5 | 2.77 | 8:56 AM | 107 | 0.14 |
| 61 St-Woodside (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 17,105 | 21,448 | 5,758 | 11,347 | 2,246 | 2,246 | 76,813 | 5:00 PM | 1,754 | 810 | 21.1 | 2.16 | 3:56 PM | 101 | 0.12 |
| 28 St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 16,939 | 20,927 | 6,956 | 9,983 | 0 | 0 | 64,469 | 8:00 AM | 1,744 | 514 | 32.9 | 3.39 | 9:00 AM | 123 | 0.24 |
| E 180 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 16,930 | 23,993 | 10,647 | 6,283 | 10,516 | 5,597 | 30,542 | 7:00 AM | 3,129 | 798 | 21.2 | 3.92 | 8:43 AM | 336 | 0.42 |
| 50 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown ![E](/src/mta_od_data/bullets/E.svg) | 16,886 | 20,127 | 6,480 | 10,406 | 4,376 | 4,376 | 47,836 | 8:00 AM | 1,468 | 830 | 20.4 | 1.77 | 3:35 PM | 238 | 0.29 |
| 28 St (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 16,828 | 20,803 | 9,959 | 6,869 | 0 | 0 | 59,761 | 5:00 PM | 1,829 | 515 | 32.7 | 3.55 | 6:50 PM | 74 | 0.14 |
| 175 St (![A](/src/mta_od_data/bullets/A.svg)) | 16,774 | 27,952 | 8,614 | 8,160 | 0 | 0 | 43,867 | 5:00 PM | 1,611 | 820 | 20.4 | 1.96 | 7:51 AM | 135 | 0.16 |
| Coney Island-Stillwell Av (![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), ![Q](/src/mta_od_data/bullets/Q.svg) | 16,759 | 20,358 | 8,322 | 8,437 | 6,514 | 6,514 | 0 | 8:00 AM | 1,414 | 1,249 | 13.4 | 1.13 | 3:46 PM | 185 | 0.15 |
| 168 St-Washington Hts (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 16,641 | 21,825 | 7,813 | 8,828 | 10,393 | 10,393 | 28,097 | 7:00 AM | 1,476 | 868 | 19.2 | 1.70 | 9:04 AM | 208 | 0.24 |
| Utica Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 16,597 | 23,116 | 12,480 | 4,117 | 4,367 | 2,550 | 58,932 | 8:00 AM | 2,753 | 1,212 | 13.7 | 2.27 | 8:08 AM | 163 | 0.13 |
| 23 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 16,554 | 25,379 | 6,341 | 10,213 | 0 | 0 | 39,429 | 5:00 PM | 1,594 | 675 | 24.5 | 2.36 | 5:25 PM | 163 | 0.24 |
| 90 St-Elmhurst Av (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 16,298 | 17,588 | 13,280 | 3,018 | 5 | 5 | 80,370 | 7:00 AM | 1,987 | 663 | 24.6 | 3.00 | 7:23 AM | 151 | 0.23 |
| Woodhaven Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 16,032 | 22,163 | 13,246 | 2,786 | 0 | 0 | 20,107 | 7:00 AM | 1,903 | 688 | 23.3 | 2.77 | 8:51 AM | 148 | 0.22 |
| WTC Cortlandt (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 15,989 | 16,041 | 14,334 | 1,654 | 0 | 0 | 17,816 | 5:00 PM | 2,412 | 528 | 30.3 | 4.57 | 5:21 PM | 123 | 0.23 |
| Grand Av-Newtown (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 15,926 | 19,583 | 13,804 | 2,122 | 0 | 0 | 31,232 | 7:00 AM | 2,421 | 684 | 23.3 | 3.54 | 8:53 AM | 186 | 0.27 |
| 103 St-Corona Plaza (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 15,920 | 17,595 | 1,192 | 14,729 | 0 | 0 | 41,512 | 5:00 PM | 2,228 | 630 | 25.3 | 3.53 | 4:44 PM | 276 | 0.44 |
| Woodhaven Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 15,868 | 21,933 | 2,633 | 13,235 | 0 | 0 | 24,134 | 5:00 PM | 1,967 | 679 | 23.4 | 2.90 | 6:04 PM | 180 | 0.26 |
| Grand Av-Newtown (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 15,810 | 19,453 | 2,064 | 13,747 | 0 | 0 | 35,305 | 6:00 PM | 1,930 | 689 | 22.9 | 2.80 | 6:02 PM | 200 | 0.29 |
| Vernon Blvd-Jackson Av (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 15,792 | 16,979 | 11,960 | 3,832 | 7 | 7 | 70,523 | 8:00 AM | 2,766 | 534 | 29.6 | 5.18 | 8:57 AM | 89 | 0.17 |
| Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 15,789 | 23,539 | 8,117 | 7,672 | 3,346 | 2,747 | 10,648 | 8:00 AM | 1,908 | 835 | 18.9 | 2.28 | 9:02 AM | 271 | 0.32 |
| 50 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown ![E](/src/mta_od_data/bullets/E.svg) | 15,781 | 18,638 | 9,280 | 6,500 | 3,123 | 3,123 | 55,939 | 4:00 PM | 1,643 | 827 | 19.1 | 1.99 | 6:04 PM | 207 | 0.25 |
| 2 Av (![F](/src/mta_od_data/bullets/F.svg)), Downtown | 15,709 | 19,949 | 4,124 | 11,585 | 0 | 0 | 61,851 | 6:00 PM | 1,605 | 1,001 | 15.7 | 1.60 | 5:47 PM | 130 | 0.13 |
| 8 St-NYU (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 15,531 | 19,918 | 3,155 | 12,376 | 18 | 18 | 29,225 | 5:00 PM | 1,439 | 563 | 27.6 | 2.55 | 5:29 PM | 189 | 0.34 |
| 168 St-Washington Hts (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 15,515 | 20,100 | 6,875 | 8,640 | 9,127 | 9,127 | 28,541 | 4:00 PM | 1,484 | 603 | 25.7 | 2.46 | 4:12 PM | 94 | 0.16 |
| 3 Av-149 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 15,397 | 23,315 | 3,348 | 12,049 | 83 | 83 | 53,105 | 5:00 PM | 1,645 | 560 | 27.5 | 2.94 | 5:02 PM | 141 | 0.25 |
| 4 Av-9 St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), SB | 15,356 | 18,605 | 4,734 | 10,623 | 9,433 | 9,433 | 32,106 | 5:00 PM | 1,694 | 1,190 | 12.9 | 1.42 | 5:01 PM | 145 | 0.12 |
| 145 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 15,343 | 21,266 | 6,208 | 9,135 | 6,022 | 5,255 | 42,388 | 5:00 PM | 1,674 | 1,487 | 10.3 | 1.13 | 5:53 PM | 142 | 0.10 |
| Canal St (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 15,326 | 20,459 | 13,692 | 1,634 | 6,808 | 6,808 | 7,895 | 5:00 PM | 1,557 | 529 | 29.0 | 2.94 | 6:20 PM | 100 | 0.19 |
| 90 St-Elmhurst Av (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 15,319 | 16,516 | 2,502 | 12,817 | 5 | 5 | 64,532 | 5:00 PM | 1,758 | 610 | 25.1 | 2.88 | 4:41 PM | 207 | 0.34 |
| Vernon Blvd-Jackson Av (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 15,229 | 16,409 | 3,464 | 11,766 | 7 | 7 | 79,319 | 5:00 PM | 2,199 | 504 | 30.2 | 4.36 | 5:37 PM | 130 | 0.26 |
| 2 Av (![F](/src/mta_od_data/bullets/F.svg)), Uptown | 15,153 | 19,278 | 10,852 | 4,301 | 0 | 0 | 60,758 | 8:00 AM | 1,379 | 905 | 16.7 | 1.52 | 8:40 AM | 109 | 0.12 |
| Flatbush Av-Brooklyn College (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 15,125 | 20,950 | 15,125 | 0 | 0 | 0 | 0 | 8:00 AM | 2,115 | 528 | 28.6 | 4.01 | 7:59 AM | 202 | 0.38 |
| 86 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 15,046 | 19,743 | 10,775 | 4,271 | 17 | 17 | 51,838 | 8:00 AM | 1,866 | 937 | 16.1 | 1.99 | 8:05 AM | 79 | 0.08 |
| Utica Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Outbound | 15,013 | 21,018 | 3,539 | 11,474 | 3,149 | 1,941 | 57,022 | 5:00 PM | 1,906 | 1,045 | 14.4 | 1.82 | 6:58 PM | 198 | 0.19 |
| 96 St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 15,002 | 18,672 | 11,605 | 3,397 | 27 | 27 | 42,830 | 8:00 AM | 1,682 | 519 | 28.9 | 3.24 | 5:56 PM | 103 | 0.20 |
| WTC Cortlandt (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 14,981 | 15,114 | 1,394 | 13,587 | 0 | 0 | 16,848 | 8:00 AM | 1,893 | 529 | 28.3 | 3.58 | 8:37 AM | 166 | 0.31 |
| 96 St (![6](/src/mta_od_data/bullets/6.svg)), The Bronx | 14,974 | 18,638 | 3,366 | 11,608 | 27 | 27 | 46,481 | 8:00 AM | 1,631 | 515 | 29.1 | 3.17 | 7:21 AM | 151 | 0.29 |
| 8 St-NYU (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 14,899 | 19,197 | 11,672 | 3,227 | 18 | 18 | 24,931 | 5:00 PM | 1,628 | 568 | 26.2 | 2.87 | 6:58 PM | 135 | 0.24 |
| Myrtle Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Outbound | 14,874 | 19,503 | 5,687 | 9,187 | 5,410 | 3,330 | 33,424 | 5:00 PM | 1,953 | 726 | 20.5 | 2.69 | 5:42 PM | 214 | 0.29 |
| 86 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 14,861 | 19,473 | 4,095 | 10,767 | 17 | 17 | 58,259 | 5:00 PM | 1,490 | 911 | 16.3 | 1.64 | 5:22 PM | 104 | 0.11 |
| Brighton Beach (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 14,832 | 19,831 | 10,623 | 4,209 | 5,734 | 2,867 | 7,748 | 7:00 AM | 1,689 | 857 | 17.3 | 1.97 | 7:44 AM | 182 | 0.21 |
| Jamaica-179 St (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 14,825 | 22,265 | 14,825 | 0 | 5 | 5 | 0 | 7:00 AM | 2,423 | 861 | 17.2 | 2.81 | 5:15 AM | 220 | 0.26 |
| Spring St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown | 14,606 | 17,316 | 4,008 | 10,597 | 0 | 0 | 37,640 | 9:00 AM | 1,559 | 836 | 17.5 | 1.87 | 8:30 AM | 104 | 0.12 |
| Bergen St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), SB | 14,588 | 17,392 | 3,161 | 11,426 | 4,200 | 3,128 | 49,509 | 5:00 PM | 1,528 | 405 | 36.0 | 3.77 | 5:35 PM | 132 | 0.33 |
| 5 Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 14,500 | 19,107 | 7,373 | 7,127 | 280 | 280 | 59,079 | 5:00 PM | 1,501 | 847 | 17.1 | 1.77 | 5:24 PM | 83 | 0.10 |
| Wall St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Uptown | 14,348 | 21,733 | 12,300 | 2,049 | 0 | 0 | 67,053 | 5:00 PM | 1,951 | 615 | 23.3 | 3.17 | 6:46 PM | 146 | 0.24 |
| Flatbush Av-Brooklyn College (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 14,342 | 19,876 | 0 | 14,342 | 0 | 0 | 0 | 6:00 PM | 1,627 | 507 | 28.3 | 3.21 | 6:13 PM | 196 | 0.39 |
| 145 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Uptown | 14,333 | 20,210 | 7,142 | 7,191 | 5,419 | 4,890 | 37,137 | 4:00 PM | 1,777 | 2,392 | 6.0 | 0.74 | 5:53 PM | 185 | 0.08 |
| Spring St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown | 14,233 | 16,883 | 9,932 | 4,302 | 0 | 0 | 35,846 | 5:00 PM | 1,764 | 837 | 17.0 | 2.11 | 5:11 PM | 104 | 0.12 |
| Astor Pl (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 14,102 | 19,194 | 10,646 | 3,456 | 0 | 0 | 46,800 | 8:00 AM | 1,250 | 620 | 22.7 | 2.02 | 10:54 PM | 62 | 0.10 |
| Wall St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Downtown | 14,023 | 21,264 | 1,761 | 12,262 | 0 | 0 | 56,085 | 8:00 AM | 1,725 | 616 | 22.8 | 2.80 | 5:51 PM | 127 | 0.21 |
| Jamaica-179 St (![F](/src/mta_od_data/bullets/F.svg)) | 13,961 | 20,980 | 0 | 13,961 | 5 | 5 | 0 | 5:00 PM | 2,130 | 880 | 15.9 | 2.42 | 5:20 PM | 220 | 0.25 |
| Canal St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Downtown, platform unknown | 13,902 | 18,718 | 3,545 | 10,357 | 8,601 | 8,601 | 15,192 | 8:00 AM | 1,462 | | | | 9:49 AM | 189 | |
| 4 Av-9 St (![R](/src/mta_od_data/bullets/R.svg)), SB | 13,808 | 16,810 | 6,846 | 6,961 | 8,767 | 8,767 | 32,724 | 4:00 PM | 1,442 | 589 | 23.4 | 2.45 | 6:57 PM | 114 | 0.19 |
| Borough Hall (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Outbound | 13,767 | 20,845 | 5,722 | 8,045 | 1,541 | 1,541 | 39,605 | 5:00 PM | 1,478 | 618 | 22.3 | 2.39 | 5:59 PM | 93 | 0.15 |
| 5 Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Queens | 13,759 | 18,130 | 6,392 | 7,366 | 280 | 280 | 47,284 | 5:00 PM | 1,334 | 849 | 16.2 | 1.57 | 9:42 AM | 91 | 0.11 |
| Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 13,529 | 20,281 | 6,264 | 7,265 | 1,507 | 1,489 | 12,093 | 5:00 PM | 1,716 | 836 | 16.2 | 2.05 | 4:42 PM | 165 | 0.20 |
| Inwood-207 St (![A](/src/mta_od_data/bullets/A.svg)) | 13,499 | 19,912 | 6,926 | 6,574 | 0 | 0 | 0 | 8:00 AM | 1,224 | 1,152 | 11.7 | 1.06 | 7:43 AM | 147 | 0.13 |
| Court St (![R](/src/mta_od_data/bullets/R.svg)) | 13,479 | 19,739 | 6,001 | 7,478 | 4,831 | 4,831 | 31,885 | 5:00 PM | 1,394 | 1,008 | 13.4 | 1.38 | 5:43 PM | 112 | 0.11 |
| Astor Pl (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 13,423 | 18,184 | 2,850 | 10,573 | 0 | 0 | 42,059 | 5:00 PM | 1,301 | 621 | 21.6 | 2.09 | 6:10 PM | 102 | 0.16 |
| 46 St-Bliss St (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 13,421 | 15,368 | 9,074 | 4,348 | 668 | 668 | 79,531 | 8:00 AM | 1,740 | 492 | 27.3 | 3.54 | 8:58 AM | 74 | 0.15 |
| 116 St-Columbia University (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 13,346 | 17,036 | 11,041 | 2,305 | 0 | 0 | 51,747 | 5:00 PM | 1,679 | 1,078 | 12.4 | 1.56 | 5:59 PM | 95 | 0.09 |
| 82 St-Jackson Hts (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 13,332 | 17,113 | 3,466 | 9,865 | 18 | 18 | 73,883 | 4:00 PM | 1,410 | 634 | 21.0 | 2.23 | 4:40 PM | 140 | 0.22 |
| 46 St-Bliss St (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 13,327 | 15,256 | 4,269 | 9,058 | 668 | 668 | 83,795 | 5:00 PM | 1,549 | 497 | 26.8 | 3.12 | 5:47 PM | 82 | 0.17 |
| Houston St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 13,308 | 17,299 | 2,477 | 10,831 | 12 | 12 | 27,155 | 8:00 AM | 1,897 | 530 | 25.1 | 3.58 | 8:29 AM | 170 | 0.32 |
| Nevins St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 13,141 | 17,884 | 7,273 | 5,869 | 4,982 | 2,629 | 92,586 | 8:00 AM | 2,273 | 818 | 16.1 | 2.78 | 8:42 AM | 134 | 0.16 |
| 116 St-Columbia University (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 13,070 | 16,679 | 2,113 | 10,957 | 0 | 0 | 53,163 | 9:00 AM | 1,291 | 1,169 | 11.2 | 1.10 | 8:55 AM | 139 | 0.12 |
| 111 St (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 13,016 | 13,403 | 10,504 | 2,512 | 0 | 0 | 44,628 | 7:00 AM | 1,845 | 544 | 23.9 | 3.39 | 5:12 AM | 155 | 0.28 |
| Houston St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 12,925 | 16,667 | 10,265 | 2,660 | 12 | 12 | 25,961 | 5:00 PM | 1,881 | 529 | 24.4 | 3.55 | 5:35 PM | 119 | 0.22 |
| 79 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 12,859 | 16,288 | 9,687 | 3,172 | 19 | 19 | 59,441 | 8:00 AM | 1,289 | 818 | 15.7 | 1.58 | 4:22 PM | 64 | 0.08 |
| 79 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 12,757 | 16,141 | 3,095 | 9,662 | 19 | 19 | 65,931 | 5:00 PM | 1,275 | 879 | 14.5 | 1.45 | 7:45 AM | 88 | 0.10 |
| Church Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 12,719 | 20,848 | 10,695 | 2,024 | 970 | 574 | 56,587 | 8:00 AM | 1,831 | 1,053 | 12.1 | 1.74 | 8:54 AM | 177 | 0.17 |
| 82 St-Jackson Hts (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 12,639 | 16,293 | 9,500 | 3,139 | 18 | 18 | 90,511 | 8:00 AM | 1,194 | 647 | 19.5 | 1.85 | 8:49 AM | 86 | 0.13 |
| E 180 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 12,623 | 17,180 | 4,229 | 8,395 | 6,300 | 3,489 | 30,433 | 6:00 PM | 1,774 | 780 | 16.2 | 2.27 | 4:40 PM | 410 | 0.53 |
| 50 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown ![C](/src/mta_od_data/bullets/C.svg) | 12,549 | 15,302 | 6,648 | 5,901 | 4,951 | 4,951 | 18,965 | 6:00 PM | 1,053 | 830 | 15.1 | 1.27 | 2:35 PM | 193 | 0.23 |
| Bergen St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), NB | 12,357 | 14,595 | 10,357 | 2,000 | 2,055 | 2,055 | 53,364 | 8:00 AM | 1,532 | 406 | 30.5 | 3.78 | 8:29 AM | 109 | 0.27 |
| Prince St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 12,281 | 15,984 | 8,290 | 3,991 | 10 | 7 | 19,868 | 5:00 PM | 1,474 | 565 | 21.7 | 2.61 | 6:56 PM | 121 | 0.21 |
| Canal St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 12,189 | 16,281 | 1,541 | 10,648 | 4,054 | 4,045 | 5,238 | 5:00 PM | 1,068 | 580 | 21.0 | 1.84 | 9:53 PM | 107 | 0.18 |
| Parkchester (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 12,184 | 19,605 | 11,050 | 1,134 | 1,617 | 1,205 | 16,637 | 7:00 AM | 2,028 | 783 | 15.6 | 2.59 | 8:56 AM | 271 | 0.35 |
| 111 St (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 12,179 | 12,512 | 2,199 | 9,981 | 0 | 0 | 32,724 | 5:00 PM | 1,385 | 544 | 22.4 | 2.55 | 5:16 PM | 188 | 0.35 |
| Grand Army Plaza (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 12,029 | 15,790 | 5,946 | 6,083 | 132 | 66 | 68,017 | 8:00 AM | 1,309 | 1,383 | 8.7 | 0.95 | 6:01 PM | 91 | 0.07 |
| Church Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), SB | 11,948 | 19,796 | 1,894 | 10,054 | 404 | 291 | 54,453 | 6:00 PM | 1,419 | 932 | 12.8 | 1.52 | 6:05 PM | 142 | 0.15 |
| Hunts Point Av (![6](/src/mta_od_data/bullets/6.svg)), NB | 11,948 | 16,902 | 3,965 | 7,983 | 4,189 | 2,212 | 33,053 | 5:00 PM | 1,699 | 567 | 21.1 | 3.00 | 6:01 PM | 205 | 0.36 |
| Parkchester (![6](/src/mta_od_data/bullets/6.svg)), NB | 11,943 | 19,186 | 1,107 | 10,835 | 1,691 | 1,242 | 15,462 | 4:00 PM | 1,506 | 810 | 14.8 | 1.86 | 6:55 PM | 204 | 0.25 |
| 110 St-Malcolm X Plaza (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 11,898 | 18,298 | 5,878 | 6,019 | 41 | 20 | 98,847 | 8:00 AM | 1,127 | 906 | 13.1 | 1.24 | 6:27 PM | 78 | 0.09 |
| 125 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown | 11,888 | 16,483 | 3,943 | 7,945 | 143 | 143 | 38,191 | 5:00 PM | 1,199 | 441 | 27.0 | 2.72 | 6:29 PM | 119 | 0.27 |
| Newkirk Plaza (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), SB | 11,863 | 15,937 | 3,093 | 8,769 | 3,900 | 2,151 | 42,374 | 6:00 PM | 1,460 | 694 | 17.1 | 2.10 | 6:38 PM | 182 | 0.26 |
| 63 Dr-Rego Park (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 11,847 | 16,980 | 9,285 | 2,562 | 0 | 0 | 13,608 | 8:00 AM | 1,659 | 684 | 17.3 | 2.43 | 8:49 AM | 121 | 0.18 |
| Cortlandt St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 11,832 | 17,823 | 6,065 | 5,767 | 2,093 | 2,093 | 14,363 | 5:00 PM | 1,264 | 676 | 17.5 | 1.87 | 9:19 AM | 128 | 0.19 |
| 28 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 11,780 | 16,880 | 3,194 | 8,586 | 0 | 0 | 48,373 | 8:00 AM | 1,280 | 526 | 22.4 | 2.43 | 9:09 AM | 92 | 0.18 |
| 28 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 11,747 | 15,508 | 4,066 | 7,681 | 1 | 1 | 45,577 | 5:00 PM | 1,011 | 562 | 20.9 | 1.80 | 5:24 PM | 106 | 0.19 |
| Canal St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 11,669 | 15,781 | 9,174 | 2,495 | 6,826 | 6,826 | 13,129 | 5:00 PM | 1,424 | 466 | 25.1 | 3.06 | 12:11 AM | 189 | 0.41 |
| Marcy Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Manhattan | 11,662 | 16,780 | 7,817 | 3,845 | 1,053 | 586 | 44,368 | 8:00 AM | 1,843 | 488 | 23.9 | 3.77 | 8:58 AM | 123 | 0.25 |
| 30 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Manhattan | 11,652 | 18,943 | 11,249 | 404 | 0 | 0 | 20,853 | 8:00 AM | 1,945 | 632 | 18.4 | 3.08 | 8:52 AM | 195 | 0.31 |
| 125 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Downtown | 11,618 | 16,081 | 7,778 | 3,840 | 143 | 143 | 40,368 | 8:00 AM | 1,132 | 440 | 26.4 | 2.58 | 5:57 PM | 75 | 0.17 |
| Fulton St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Downtown | 11,603 | 16,214 | 1,269 | 10,334 | 6,321 | 6,321 | 4,253 | 8:00 AM | 1,344 | 847 | 13.7 | 1.59 | 9:12 AM | 208 | 0.25 |
| 81 St-Museum of Natural History (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 11,572 | 14,476 | 1,657 | 9,915 | 0 | 0 | 35,639 | 11:00 AM | 927 | 682 | 17.0 | 1.36 | 10:04 AM | 95 | 0.14 |
| Prince St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 11,547 | 14,922 | 3,170 | 8,377 | 3 | 3 | 24,003 | 5:00 PM | 1,057 | 563 | 20.5 | 1.88 | 4:33 PM | 111 | 0.20 |
| 81 St-Museum of Natural History (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 11,503 | 14,416 | 9,820 | 1,684 | 0 | 0 | 35,435 | 5:00 PM | 1,798 | 682 | 16.9 | 2.64 | 5:45 PM | 165 | 0.24 |
| Nostrand Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Outbound A | 11,492 | 14,803 | 3,111 | 8,381 | 1,331 | 1,331 | 48,331 | 6:00 PM | 1,790 | 1,348 | 8.5 | 1.33 | 6:23 PM | 144 | 0.11 |
| 28 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 11,455 | 16,319 | 8,218 | 3,237 | 0 | 0 | 45,704 | 5:00 PM | 1,327 | 524 | 21.9 | 2.54 | 5:05 PM | 74 | 0.14 |
| Myrtle-Wyckoff Avs (![M](/src/mta_od_data/bullets/M.svg)), Inbound | 11,425 | 13,632 | 5,248 | 6,177 | 9,121 | 9,121 | 7,881 | 8:00 AM | 1,304 | 646 | 17.7 | 2.02 | 7:49 AM | 149 | 0.23 |
| 30 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Astoria | 11,391 | 18,525 | 437 | 10,954 | 0 | 0 | 20,346 | 5:00 PM | 1,456 | 591 | 19.3 | 2.46 | 5:36 PM | 167 | 0.28 |
| 23 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 11,372 | 16,163 | 7,689 | 3,683 | 0 | 0 | 41,252 | 5:00 PM | 1,209 | 508 | 22.4 | 2.38 | 3:25 PM | 62 | 0.12 |
| Carroll St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), NB | 11,310 | 13,317 | 9,625 | 1,685 | 500 | 500 | 45,740 | 8:00 AM | 1,685 | 770 | 14.7 | 2.19 | 8:33 AM | 134 | 0.17 |
| Elmhurst Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 11,298 | 13,053 | 9,738 | 1,560 | 0 | 0 | 43,475 | 7:00 AM | 1,641 | 699 | 16.2 | 2.35 | 8:39 AM | 123 | 0.18 |
| Spring St (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 11,205 | 13,182 | 9,227 | 1,979 | 0 | 0 | 19,608 | 5:00 PM | 1,162 | 591 | 18.9 | 1.96 | 6:41 PM | 58 | 0.10 |
| 23 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 11,176 | 16,017 | 3,318 | 7,858 | 0 | 0 | 43,709 | 8:00 AM | 1,078 | 504 | 22.2 | 2.14 | 9:10 AM | 75 | 0.15 |
| Elmhurst Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 11,155 | 12,899 | 1,562 | 9,593 | 0 | 0 | 47,490 | 6:00 PM | 1,285 | | | | 6:00 PM | 128 | |
| 116 St (![6](/src/mta_od_data/bullets/6.svg)), The Bronx | 11,145 | 15,488 | 4,407 | 6,738 | 137 | 137 | 35,752 | 5:00 PM | 1,098 | 417 | 26.7 | 2.63 | 4:46 PM | 73 | 0.17 |
| Newkirk Plaza (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 11,137 | 15,101 | 8,605 | 2,532 | 2,843 | 1,623 | 44,459 | 8:00 AM | 1,786 | 690 | 16.1 | 2.59 | 8:51 AM | 156 | 0.23 |
| DeKalb Av (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 11,136 | 12,123 | 8,998 | 2,138 | 0 | 0 | 48,773 | 8:00 AM | 1,570 | 545 | 20.4 | 2.88 | 7:06 AM | 71 | 0.13 |
| Fulton St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Brooklyn | 11,110 | 15,519 | 9,929 | 1,181 | 6,429 | 6,429 | 3,993 | 5:00 PM | 1,281 | 849 | 13.1 | 1.51 | 6:02 PM | 127 | 0.15 |
| Carroll St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), SB | 11,100 | 13,064 | 1,678 | 9,422 | 500 | 500 | 43,248 | 6:00 PM | 1,313 | 905 | 12.3 | 1.45 | 6:03 PM | 127 | 0.14 |
| 63 Dr-Rego Park (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 11,061 | 15,870 | 2,257 | 8,804 | 0 | 0 | 17,963 | 5:00 PM | 1,474 | 688 | 16.1 | 2.14 | 5:32 PM | 136 | 0.20 |
| 28 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 10,963 | 14,485 | 6,961 | 4,002 | 1 | 1 | 42,362 | 5:00 PM | 1,273 | 563 | 19.5 | 2.26 | 6:25 PM | 100 | 0.18 |
| Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), SB | 10,883 | 15,279 | 1,934 | 8,949 | 987 | 512 | 16,401 | 5:00 PM | 1,539 | 804 | 13.5 | 1.91 | 5:36 PM | 199 | 0.25 |
| Cortlandt St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 10,869 | 16,274 | 5,315 | 5,554 | 1,744 | 1,744 | 15,257 | 5:00 PM | 1,280 | 677 | 16.0 | 1.89 | 5:36 PM | 117 | 0.17 |
| Spring St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 10,826 | 12,668 | 1,458 | 9,368 | 0 | 0 | 14,428 | 5:00 PM | 890 | 614 | 17.6 | 1.45 | 9:08 AM | 70 | 0.11 |
| 103 St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 10,784 | 14,395 | 7,285 | 3,499 | 52 | 52 | 38,942 | 8:00 AM | 1,387 | 417 | 25.9 | 3.33 | 8:43 AM | 62 | 0.15 |
| Canal St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 10,758 | 15,068 | 5,123 | 5,636 | 5,324 | 5,302 | 16,074 | 5:00 PM | 1,130 | 643 | 16.7 | 1.76 | 6:01 PM | 100 | 0.16 |
| Marcy Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Outbound | 10,741 | 15,298 | 3,442 | 7,300 | 118 | 118 | 41,279 | 5:00 PM | 1,279 | 529 | 20.3 | 2.42 | 6:27 PM | 107 | 0.20 |
| Clark St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 10,728 | 11,725 | 5,254 | 5,474 | 0 | 0 | 80,828 | 5:00 PM | 1,036 | 339 | 31.6 | 3.06 | 5:52 PM | 84 | 0.25 |
| Christopher St-Stonewall (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 10,721 | 11,638 | 1,996 | 8,726 | 0 | 0 | 35,991 | 6:00 PM | 1,018 | 524 | 20.5 | 1.94 | 5:54 PM | 74 | 0.14 |
| 7 Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), SB | 10,712 | 13,147 | 1,225 | 9,487 | 291 | 155 | 28,239 | 5:00 PM | 1,296 | 1,010 | 10.6 | 1.28 | 5:29 PM | 177 | 0.18 |
| 7 Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), NB | 10,643 | 13,078 | 9,328 | 1,315 | 246 | 133 | 30,321 | 8:00 AM | 1,599 | 1,042 | 10.2 | 1.53 | 7:30 AM | 236 | 0.23 |
| Myrtle-Wyckoff Avs (![M](/src/mta_od_data/bullets/M.svg)), Middle Village | 10,632 | 12,518 | 5,605 | 5,026 | 8,152 | 8,152 | 7,648 | 5:00 PM | 1,240 | 670 | 15.9 | 1.85 | 4:26 PM | 142 | 0.21 |
| Nostrand Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Manhattan A | 10,630 | 13,553 | 8,188 | 2,442 | 359 | 359 | 49,945 | 8:00 AM | 1,939 | 1,301 | 8.2 | 1.49 | 8:14 AM | 120 | 0.09 |
| 116 St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 10,537 | 14,611 | 6,616 | 3,920 | 137 | 137 | 31,678 | 8:00 AM | 1,383 | 415 | 25.4 | 3.33 | 7:58 AM | 67 | 0.16 |
| Steinway St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 10,533 | 16,160 | 3,522 | 7,011 | 48 | 48 | 41,202 | 5:00 PM | 1,232 | 686 | 15.4 | 1.80 | 6:07 PM | 105 | 0.15 |
| Prospect Park (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![S](/src/mta_od_data/bullets/S.svg)), SB | 10,473 | 14,033 | 3,666 | 6,807 | 2,912 | 2,912 | 64,305 | 6:00 PM | 1,170 | 1,062 | 9.9 | 1.10 | 5:48 PM | 114 | 0.11 |
| DeKalb Av (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 10,465 | 11,408 | 1,841 | 8,625 | 0 | 0 | 45,701 | 6:00 PM | 1,201 | 542 | 19.3 | 2.21 | 4:47 PM | 84 | 0.16 |
| Christopher St-Stonewall (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 10,409 | 11,213 | 8,312 | 2,097 | 0 | 0 | 34,128 | 5:00 PM | 936 | 524 | 19.9 | 1.79 | 10:59 PM | 62 | 0.12 |
| Broadway (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Manhattan | 10,366 | 10,907 | 9,878 | 488 | 0 | 0 | 31,614 | 8:00 AM | 1,786 | 600 | 17.3 | 2.98 | 8:54 AM | 176 | 0.29 |
| Broadway (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Astoria | 10,338 | 10,896 | 515 | 9,822 | 0 | 0 | 30,784 | 5:00 PM | 1,347 | 593 | 17.4 | 2.27 | 5:34 PM | 151 | 0.26 |
| Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 10,337 | 14,587 | 8,906 | 1,430 | 44 | 41 | 16,940 | 8:00 AM | 1,555 | 788 | 13.1 | 1.97 | 8:42 AM | 150 | 0.19 |
| 21 St-Queensbridge (![M](/src/mta_od_data/bullets/M.svg)), Manhattan | 10,322 | 12,691 | 7,073 | 3,249 | 21 | 20 | 60,670 | 8:00 AM | 1,248 | 680 | 15.2 | 1.84 | 9:03 AM | 89 | 0.13 |
| Cathedral Pkwy (110 St) (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 10,314 | 12,548 | 8,536 | 1,778 | 0 | 0 | 61,010 | 8:00 AM | 997 | 1,243 | 8.3 | 0.80 | 4:06 PM | 56 | 0.05 |
| Cathedral Pkwy (110 St) (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 10,284 | 12,514 | 1,821 | 8,463 | 0 | 0 | 62,299 | 5:00 PM | 950 | 1,215 | 8.5 | 0.78 | 6:28 PM | 77 | 0.06 |
| 103 St (![6](/src/mta_od_data/bullets/6.svg)), The Bronx | 10,226 | 13,651 | 3,368 | 6,858 | 52 | 52 | 42,989 | 4:00 PM | 952 | 420 | 24.3 | 2.27 | 3:24 PM | 75 | 0.18 |
| Woodlawn (![4](/src/mta_od_data/bullets/4.svg)) | 10,168 | 14,221 | 5,184 | 4,984 | 0 | 0 | 0 | 7:00 AM | 985 | 790 | 12.9 | 1.25 | 5:01 PM | 150 | 0.19 |
| Hunts Point Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 10,153 | 14,212 | 7,343 | 2,810 | 2,410 | 1,322 | 36,141 | 7:00 AM | 1,766 | 638 | 15.9 | 2.77 | 8:42 AM | 198 | 0.31 |
| Church Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), NB | 10,101 | 13,059 | 8,013 | 2,088 | 2,514 | 1,272 | 15,021 | 7:00 AM | 1,440 | 490 | 20.6 | 2.94 | 7:47 AM | 151 | 0.31 |
| 15 St-Prospect Park (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 10,099 | 13,527 | 5,021 | 5,078 | 5 | 2 | 50,071 | 8:00 AM | 1,059 | 513 | 19.7 | 2.06 | 5:31 PM | 73 | 0.14 |
| 103 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 10,079 | 12,741 | 8,452 | 1,627 | 0 | 0 | 67,919 | 8:00 AM | 1,244 | 803 | 12.5 | 1.55 | 8:58 AM | 72 | 0.09 |
| Ozone Park-Lefferts Blvd (![A](/src/mta_od_data/bullets/A.svg)) | 10,039 | 15,426 | 5,155 | 4,885 | 0 | 0 | 0 | 7:00 AM | 1,024 | 1,110 | 9.0 | 0.92 | 5:16 PM | 219 | 0.20 |
| 103 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 10,016 | 12,651 | 1,641 | 8,375 | 0 | 0 | 69,121 | 5:00 PM | 997 | 771 | 13.0 | 1.29 | 5:17 PM | 88 | 0.11 |
| Church Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Flatbush | 10,007 | 13,292 | 1,767 | 8,240 | 2,725 | 1,363 | 20,878 | 5:00 PM | 1,997 | 512 | 19.5 | 3.90 | 6:25 PM | 214 | 0.42 |
| 21 St-Queensbridge (![M](/src/mta_od_data/bullets/M.svg)), Outbound | 10,002 | 12,380 | 3,167 | 6,835 | 20 | 20 | 63,751 | 5:00 PM | 1,050 | 689 | 14.5 | 1.52 | 5:31 PM | 88 | 0.13 |
| Steinway St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 9,999 | 15,345 | 6,676 | 3,323 | 48 | 48 | 34,895 | 8:00 AM | 1,407 | 697 | 14.3 | 2.02 | 8:48 AM | 95 | 0.14 |
| Fresh Pond Rd (![M](/src/mta_od_data/bullets/M.svg)) | 9,929 | 12,492 | 5,061 | 4,867 | 0 | 0 | 6,162 | 7:00 AM | 923 | 1,444 | 6.9 | 0.64 | 5:16 PM | 128 | 0.09 |
| 86 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 9,913 | 11,621 | 2,125 | 7,787 | 0 | 0 | 29,509 | 6:00 PM | 943 | 650 | 15.3 | 1.45 | 5:41 PM | 97 | 0.15 |
| 135 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Downtown | 9,862 | 15,518 | 6,965 | 2,897 | 706 | 518 | 37,242 | 8:00 AM | 1,209 | 214 | 46.2 | 5.66 | 8:02 AM | 196 | 0.92 |
| 137 St-City College (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 9,802 | 13,624 | 7,909 | 1,893 | 0 | 0 | 41,611 | 8:00 AM | 1,134 | 1,005 | 9.7 | 1.13 | 9:10 AM | 67 | 0.07 |
| 137 St-City College (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 9,785 | 13,593 | 1,903 | 7,881 | 0 | 0 | 42,795 | 6:00 PM | 863 | 1,189 | 8.2 | 0.73 | 5:23 PM | 80 | 0.07 |
| 8 Av (![N](/src/mta_od_data/bullets/N.svg)), Manhattan | 9,761 | 12,084 | 6,593 | 3,168 | 0 | 0 | 24,634 | 8:00 AM | 1,115 | 760 | 12.8 | 1.47 | 9:22 AM | 100 | 0.13 |
| 50 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) | 9,754 | 11,663 | 4,980 | 4,774 | 2,548 | 2,548 | 22,002 | 3:00 PM | 735 | 828 | 11.8 | 0.89 | 6:37 AM | 149 | 0.18 |
| Norwood-205 St (![D](/src/mta_od_data/bullets/D.svg)) | 9,671 | 17,839 | 4,840 | 4,831 | 0 | 0 | 0 | 7:00 AM | 906 | 1,118 | 8.6 | 0.81 | 6:14 AM | 128 | 0.11 |
| 86 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 9,653 | 11,340 | 7,659 | 1,994 | 0 | 0 | 29,459 | 8:00 AM | 1,118 | 650 | 14.9 | 1.72 | 8:48 AM | 96 | 0.15 |
| 8 Av (![N](/src/mta_od_data/bullets/N.svg)), Coney Island | 9,636 | 11,989 | 3,233 | 6,402 | 0 | 0 | 24,419 | 5:00 PM | 1,025 | 721 | 13.4 | 1.42 | 5:12 PM | 111 | 0.15 |
| Greenpoint Av (![G](/src/mta_od_data/bullets/G.svg)), SB | 9,635 | 10,790 | 4,761 | 4,874 | 0 | 0 | 25,372 | 5:00 PM | 1,086 | 762 | 12.6 | 1.43 | 5:34 PM | 104 | 0.14 |
| Euclid Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 9,612 | 13,700 | 8,423 | 1,189 | 1,947 | 1,218 | 33,354 | 7:00 AM | 1,379 | 761 | 12.6 | 1.81 | 7:18 AM | 140 | 0.18 |
| Greenpoint Av (![G](/src/mta_od_data/bullets/G.svg)), Queens | 9,516 | 10,618 | 4,761 | 4,755 | 0 | 0 | 24,904 | 6:00 PM | 906 | 793 | 12.0 | 1.14 | 6:20 PM | 84 | 0.11 |
| 135 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown | 9,454 | 14,908 | 2,697 | 6,757 | 330 | 330 | 35,377 | 5:00 PM | 938 | 421 | 22.5 | 2.23 | 6:31 PM | 93 | 0.22 |
| 72 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 9,297 | 9,689 | 1,353 | 7,944 | 3 | 3 | 44,201 | 5:00 PM | 789 | 761 | 12.2 | 1.04 | 5:38 PM | 81 | 0.11 |
| 40 St-Lowery St (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 9,154 | 11,214 | 6,126 | 3,028 | 196 | 196 | 85,577 | 8:00 AM | 1,472 | 614 | 14.9 | 2.40 | 8:59 AM | 62 | 0.10 |
| 40 St-Lowery St (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 9,110 | 11,164 | 2,964 | 6,146 | 196 | 196 | 89,890 | 5:00 PM | 1,096 | 498 | 18.3 | 2.20 | 5:46 PM | 59 | 0.12 |
| Van Cortlandt Park-242 St (![1](/src/mta_od_data/bullets/1.svg)) | 9,100 | 14,488 | 4,663 | 4,436 | 0 | 0 | 0 | 7:00 AM | 972 | 730 | 12.5 | 1.33 | 7:34 AM | 107 | 0.15 |
| 72 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 9,092 | 9,494 | 7,773 | 1,319 | 3 | 3 | 43,936 | 4:00 PM | 1,008 | 761 | 11.9 | 1.32 | 4:30 PM | 99 | 0.13 |
| Borough Hall (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 9,073 | 13,473 | 6,318 | 2,755 | 2,470 | 2,470 | 38,033 | 8:00 AM | 1,308 | 767 | 11.8 | 1.71 | 9:01 AM | 166 | 0.22 |
| City Hall (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 9,045 | 13,257 | 4,494 | 4,550 | 0 | 0 | 38,026 | 5:00 PM | 973 | 1,541 | 5.9 | 0.63 | 8:51 AM | 80 | 0.05 |
| Coney Island-Stillwell Av (![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), ![N](/src/mta_od_data/bullets/N.svg) | 9,016 | 10,048 | 4,389 | 4,627 | 3,678 | 3,678 | 0 | 4:00 PM | 879 | 1,592 | 5.7 | 0.55 | 4:20 PM | 116 | 0.07 |
| Astoria Blvd (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Manhattan | 8,989 | 2,546 | 8,836 | 152 | 0 | 0 | 12,420 | 8:00 AM | 1,576 | 1,060 | 8.5 | 1.49 | 8:51 AM | 159 | 0.15 |
| Euclid Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Queens | 8,965 | 12,813 | 1,040 | 7,925 | 1,689 | 1,089 | 30,713 | 5:00 PM | 940 | 769 | 11.7 | 1.22 | 6:43 AM | 147 | 0.19 |
| Brighton Beach (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), SB | 8,962 | 12,511 | 1,486 | 7,476 | 203 | 101 | 10,859 | 5:00 PM | 912 | 904 | 9.9 | 1.01 | 4:19 PM | 95 | 0.11 |
| Mets-Willets Point (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 8,954 | 7,234 | 7,914 | 1,040 | 1,105 | 773 | 39,226 | 10:00 PM | 1,249 | 1,407 | 6.4 | 0.89 | 11:01 PM | 185 | 0.13 |
| 33 St-Rawson St (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 8,941 | 11,471 | 4,202 | 4,739 | 9 | 9 | 86,964 | 7:00 AM | 1,109 | 513 | 17.4 | 2.16 | 7:45 AM | 78 | 0.15 |
| Pelham Bay Park (![6](/src/mta_od_data/bullets/6.svg)) | 8,906 | 14,347 | 4,656 | 4,250 | 0 | 0 | 0 | 7:00 AM | 930 | 722 | 12.3 | 1.29 | 8:45 AM | 111 | 0.15 |
| 33 St-Rawson St (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 8,900 | 11,426 | 4,512 | 4,388 | 9 | 9 | 91,524 | 2:00 PM | 963 | 449 | 19.8 | 2.15 | 3:07 PM | 73 | 0.16 |
| Nassau Av (![G](/src/mta_od_data/bullets/G.svg)), Queens | 8,878 | 10,572 | 4,158 | 4,719 | 0 | 0 | 25,500 | 8:00 AM | 916 | 499 | 17.8 | 1.83 | 6:09 PM | 81 | 0.16 |
| Nassau Av (![G](/src/mta_od_data/bullets/G.svg)), SB | 8,850 | 10,621 | 4,607 | 4,244 | 0 | 0 | 25,889 | 5:00 PM | 999 | 498 | 17.8 | 2.01 | 5:57 PM | 89 | 0.18 |
| Bay Ridge-95 St (![R](/src/mta_od_data/bullets/R.svg)) | 8,804 | 12,040 | 4,546 | 4,258 | 0 | 0 | 0 | 8:00 AM | 856 | 849 | 10.4 | 1.01 | 5:18 PM | 118 | 0.14 |
| Astoria Blvd (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Astoria | 8,758 | 2,483 | 162 | 8,596 | 0 | 0 | 12,187 | 5:00 PM | 1,174 | 990 | 8.8 | 1.19 | 5:37 PM | 133 | 0.13 |
| Franklin Av (![S](/src/mta_od_data/bullets/S.svg)) | 8,708 | 11,744 | 4,618 | 4,090 | 6,681 | 6,681 | 0 | 5:00 PM | 735 | 196 | 44.5 | 3.76 | 8:58 AM | 119 | 0.61 |
| Borough Hall (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Outbound | 8,652 | 12,911 | 3,619 | 5,034 | 1,622 | 1,622 | 34,863 | 5:00 PM | 1,002 | 795 | 10.9 | 1.26 | 5:53 PM | 92 | 0.12 |
| 96 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 8,591 | 11,098 | 2,277 | 6,313 | 0 | 0 | 25,321 | 5:00 PM | 853 | 611 | 14.1 | 1.40 | 5:43 PM | 84 | 0.14 |
| 110 St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 8,489 | 11,015 | 6,318 | 2,171 | 2 | 2 | 36,123 | 8:00 AM | 1,110 | 418 | 20.3 | 2.66 | 8:40 AM | 57 | 0.14 |
| 53 St (![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 8,441 | 10,403 | 6,486 | 1,956 | 173 | 173 | 24,194 | 7:00 AM | 967 | 684 | 12.3 | 1.41 | 7:28 AM | 107 | 0.16 |
| Graham Av (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 8,441 | 10,082 | 1,221 | 7,220 | 0 | 0 | 70,860 | 6:00 PM | 1,041 | 559 | 15.1 | 1.86 | 4:40 PM | 61 | 0.11 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), SB | 8,381 | 11,163 | 1,798 | 6,583 | 0 | 0 | 69,315 | 5:00 PM | 1,112 | 736 | 11.4 | 1.51 | 5:34 PM | 111 | 0.15 |
| Graham Av (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 8,353 | 9,976 | 7,185 | 1,168 | 0 | 0 | 73,442 | 8:00 AM | 1,290 | 550 | 15.2 | 2.35 | 8:28 AM | 56 | 0.10 |
| Jefferson St (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 8,258 | 7,810 | 1,492 | 6,766 | 0 | 0 | 52,833 | 6:00 PM | 898 | 540 | 15.3 | 1.66 | 4:46 PM | 58 | 0.11 |
| Canal St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 8,257 | 11,285 | 3,501 | 4,756 | 2,820 | 2,808 | 18,647 | 5:00 PM | 827 | 634 | 13.0 | 1.31 | 2:25 PM | 90 | 0.14 |
| Church Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 8,245 | 10,892 | 7,574 | 671 | 602 | 301 | 23,410 | 7:00 AM | 1,419 | 516 | 16.0 | 2.75 | 7:52 AM | 233 | 0.45 |
| 96 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 8,230 | 10,645 | 6,109 | 2,121 | 0 | 0 | 25,345 | 8:00 AM | 970 | 611 | 13.5 | 1.59 | 4:27 PM | 78 | 0.13 |
| Grant Av (![A](/src/mta_od_data/bullets/A.svg)) | 8,229 | 12,149 | 4,214 | 4,016 | 143 | 72 | 58,827 | 7:00 AM | 772 | 1,230 | 6.7 | 0.63 | 7:40 AM | 64 | 0.05 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 8,209 | 10,916 | 6,456 | 1,753 | 0 | 0 | 72,687 | 8:00 AM | 1,326 | 678 | 12.1 | 1.96 | 8:59 AM | 116 | 0.17 |
| Jefferson St (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 8,208 | 7,743 | 6,602 | 1,606 | 0 | 0 | 56,165 | 8:00 AM | 868 | 551 | 14.9 | 1.57 | 8:21 AM | 36 | 0.07 |
| New Lots Av (![3](/src/mta_od_data/bullets/3.svg)) | 8,139 | 11,142 | 4,250 | 3,888 | 175 | 88 | 0 | 7:00 AM | 802 | 735 | 11.1 | 1.09 | 7:53 AM | 123 | 0.17 |
| 157 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 8,119 | 12,736 | 5,931 | 2,188 | 0 | 0 | 33,722 | 8:00 AM | 915 | 934 | 8.7 | 0.98 | 8:57 AM | 67 | 0.07 |
| Jamaica-Van Wyck (![E](/src/mta_od_data/bullets/E.svg)) | 8,097 | 9,700 | 4,088 | 4,009 | 40 | 20 | 79,917 | 7:00 AM | 811 | 1,261 | 6.4 | 0.64 | 5:57 PM | 73 | 0.06 |
| 157 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 8,086 | 12,673 | 2,208 | 5,878 | 0 | 0 | 34,973 | 5:00 PM | 809 | 1,044 | 7.7 | 0.78 | 5:27 PM | 64 | 0.06 |
| 181 St (![A](/src/mta_od_data/bullets/A.svg)), Downtown | 8,050 | 11,461 | 7,682 | 369 | 0 | 0 | 14,968 | 8:00 AM | 1,195 | 710 | 11.3 | 1.68 | 7:50 AM | 133 | 0.19 |
| 110 St (![6](/src/mta_od_data/bullets/6.svg)), The Bronx | 8,028 | 10,418 | 2,080 | 5,948 | 2 | 2 | 40,410 | 5:00 PM | 849 | 416 | 19.3 | 2.04 | 4:45 PM | 61 | 0.15 |
| 181 St (![1](/src/mta_od_data/bullets/1.svg)), The Bronx | 8,018 | 11,527 | 1,847 | 6,170 | 0 | 0 | 29,246 | 5:00 PM | 838 | 794 | 10.1 | 1.06 | 4:10 PM | 75 | 0.09 |
| 181 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 7,996 | 11,467 | 6,401 | 1,595 | 0 | 0 | 30,524 | 7:00 AM | 859 | 753 | 10.6 | 1.14 | 9:01 AM | 77 | 0.10 |
| Roosevelt Island (![M](/src/mta_od_data/bullets/M.svg)), Downtown | 7,911 | 8,536 | 6,795 | 1,116 | 198 | 198 | 66,627 | 8:00 AM | 1,060 | 791 | 10.0 | 1.34 | 8:58 AM | 74 | 0.09 |
| Roosevelt Island (![M](/src/mta_od_data/bullets/M.svg)), Queens | 7,806 | 8,452 | 1,064 | 6,742 | 198 | 198 | 69,522 | 5:00 PM | 904 | 789 | 9.9 | 1.15 | 5:29 PM | 86 | 0.11 |
| 181 St (![A](/src/mta_od_data/bullets/A.svg)), Uptown | 7,791 | 11,082 | 319 | 7,473 | 0 | 0 | 14,453 | 6:00 PM | 982 | 713 | 10.9 | 1.38 | 6:01 PM | 116 | 0.16 |
| 116 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Downtown | 7,776 | 11,437 | 5,744 | 2,032 | 62 | 62 | 46,114 | 8:00 AM | 944 | 408 | 19.1 | 2.31 | 8:14 AM | 44 | 0.11 |
| 116 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown | 7,737 | 11,405 | 2,056 | 5,681 | 62 | 62 | 44,079 | 5:00 PM | 814 | 399 | 19.4 | 2.04 | 6:28 PM | 90 | 0.23 |
| Far Rockaway-Mott Av (![A](/src/mta_od_data/bullets/A.svg)) | 7,632 | 13,196 | 4,123 | 3,509 | 0 | 0 | 0 | 7:00 AM | 703 | 1,471 | 5.2 | 0.48 | 6:37 AM | 132 | 0.09 |
| 125 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 7,621 | 8,455 | 6,076 | 1,545 | 0 | 0 | 47,975 | 5:00 PM | 849 | 491 | 15.5 | 1.73 | 5:48 PM | 44 | 0.09 |
| Forest Av (![M](/src/mta_od_data/bullets/M.svg)) | 7,604 | 8,966 | 3,900 | 3,704 | 0 | 0 | 15,522 | 5:00 PM | 686 | 974 | 7.8 | 0.71 | 5:14 PM | 98 | 0.10 |
| 125 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 7,588 | 8,405 | 1,494 | 6,094 | 0 | 0 | 49,182 | 5:00 PM | 687 | 455 | 16.7 | 1.51 | 8:40 AM | 69 | 0.15 |
| Flushing Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)), Manhattan | 7,562 | 9,622 | 3,992 | 3,569 | 267 | 267 | 28,745 | 8:00 AM | 825 | 517 | 14.6 | 1.60 | 8:18 AM | 83 | 0.16 |
| Flushing Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)), Outbound | 7,546 | 9,637 | 3,661 | 3,885 | 267 | 267 | 25,620 | 5:00 PM | 743 | 520 | 14.5 | 1.43 | 5:03 PM | 65 | 0.13 |
| Bedford-Nostrand Avs (![G](/src/mta_od_data/bullets/G.svg)), Queens | 7,502 | 9,507 | 4,157 | 3,344 | 0 | 0 | 24,333 | 8:00 AM | 769 | 658 | 11.4 | 1.17 | 8:50 AM | 86 | 0.13 |
| Church Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), SB | 7,409 | 9,766 | 785 | 6,624 | 37 | 33 | 14,172 | 5:00 PM | 878 | 507 | 14.6 | 1.73 | 5:33 PM | 93 | 0.18 |
| Fordham Rd (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 7,405 | 10,572 | 6,915 | 490 | 0 | 0 | 20,269 | 7:00 AM | 865 | 585 | 12.6 | 1.48 | 8:55 AM | 62 | 0.11 |
| 45 St (![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 7,327 | 8,791 | 6,152 | 1,175 | 55 | 55 | 29,505 | 7:00 AM | 928 | 685 | 10.7 | 1.35 | 8:53 AM | 103 | 0.15 |
| Halsey St (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 7,272 | 7,927 | 5,748 | 1,524 | 0 | 0 | 29,945 | 8:00 AM | 927 | 552 | 13.2 | 1.68 | 8:53 AM | 68 | 0.12 |
| Union St (![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 7,203 | 8,246 | 5,565 | 1,638 | 3 | 3 | 40,042 | 8:00 AM | 1,019 | 679 | 10.6 | 1.50 | 8:48 AM | 103 | 0.15 |
| Tremont Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 7,162 | 11,646 | 6,457 | 706 | 975 | 690 | 22,818 | 8:00 AM | 1,292 | 1,246 | 5.7 | 1.04 | 7:51 AM | 160 | 0.13 |
| Livonia Av (![L](/src/mta_od_data/bullets/L.svg)), Canarsie | 7,147 | 9,523 | 1,419 | 5,728 | 4,966 | 4,966 | 13,663 | 5:00 PM | 704 | 371 | 19.3 | 1.90 | 2:59 PM | 65 | 0.18 |
| Fordham Rd (![4](/src/mta_od_data/bullets/4.svg)), NB | 7,134 | 10,210 | 563 | 6,571 | 0 | 0 | 19,458 | 5:00 PM | 788 | 588 | 12.1 | 1.34 | 6:13 PM | 107 | 0.18 |
| 145 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 7,128 | 9,749 | 1,641 | 5,488 | 0 | 0 | 39,211 | 5:00 PM | 688 | 890 | 8.0 | 0.77 | 5:25 PM | 64 | 0.07 |
| 53 St (![R](/src/mta_od_data/bullets/R.svg)), SB | 7,128 | 8,774 | 1,454 | 5,674 | 173 | 173 | 24,920 | 5:00 PM | 747 | 682 | 10.4 | 1.10 | 5:09 PM | 123 | 0.18 |
| 231 St (![1](/src/mta_od_data/bullets/1.svg)), Manhattan | 7,089 | 10,333 | 6,969 | 119 | 0 | 0 | 8,283 | 7:00 AM | 998 | 511 | 13.9 | 1.95 | 8:52 AM | 104 | 0.20 |
| 145 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 7,052 | 9,662 | 5,452 | 1,600 | 0 | 0 | 38,052 | 8:00 AM | 720 | 723 | 9.8 | 1.00 | 8:59 AM | 63 | 0.09 |
| Fordham Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 7,027 | 12,912 | 6,855 | 172 | 214 | 214 | 13,830 | 7:00 AM | 854 | 1,393 | 5.0 | 0.61 | 7:11 AM | 95 | 0.07 |
| Franklin Av (![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 7,011 | 9,747 | 3,301 | 3,710 | 3,433 | 3,433 | 22,325 | 8:00 AM | 801 | 729 | 9.6 | 1.10 | 8:28 AM | 79 | 0.11 |
| 231 St (![1](/src/mta_od_data/bullets/1.svg)), Van Cortlandt | 7,009 | 10,221 | 116 | 6,893 | 0 | 0 | 8,051 | 5:00 PM | 805 | 530 | 13.2 | 1.52 | 4:19 PM | 83 | 0.16 |
| Crescent St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 7,003 | 9,732 | 3,504 | 3,499 | 48 | 24 | 39,949 | 7:00 AM | 596 | 752 | 9.3 | 0.79 | 7:05 AM | 51 | 0.07 |
| Burnside Av (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 6,989 | 10,578 | 6,234 | 755 | 32 | 32 | 29,884 | 7:00 AM | 803 | 991 | 7.1 | 0.81 | 8:58 AM | 66 | 0.07 |
| 167 St (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 6,985 | 9,116 | 5,988 | 998 | 0 | 0 | 44,770 | 7:00 AM | 911 | 609 | 11.5 | 1.50 | 6:08 AM | 73 | 0.12 |
| Union St (![R](/src/mta_od_data/bullets/R.svg)), SB | 6,954 | 7,968 | 1,548 | 5,406 | 3 | 3 | 38,137 | 6:00 PM | 840 | 676 | 10.3 | 1.24 | 6:48 PM | 96 | 0.14 |
| Halsey St (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 6,947 | 7,572 | 1,444 | 5,503 | 0 | 0 | 27,584 | 5:00 PM | 814 | 550 | 12.6 | 1.48 | 4:50 PM | 61 | 0.11 |
| 46 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 6,935 | 9,528 | 5,243 | 1,692 | 9 | 9 | 32,974 | 8:00 AM | 1,083 | 694 | 10.0 | 1.56 | 9:01 AM | 83 | 0.12 |
| Chambers St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Downtown | 6,931 | 9,755 | 1,391 | 5,540 | 3,859 | 3,859 | 13,197 | 8:00 AM | 933 | 660 | 10.5 | 1.41 | 9:11 AM | 154 | 0.23 |
| 3 Av (![L](/src/mta_od_data/bullets/L.svg)), Brooklyn | 6,918 | 7,213 | 3,485 | 3,433 | 0 | 0 | 107,279 | 6:00 PM | 738 | 559 | 12.4 | 1.32 | 4:13 PM | 31 | 0.06 |
| Burnside Av (![4](/src/mta_od_data/bullets/4.svg)), NB | 6,886 | 10,399 | 1,003 | 5,883 | 475 | 254 | 28,266 | 4:00 PM | 676 | 932 | 7.4 | 0.73 | 1:11 AM | 148 | 0.16 |
| Kingsbridge Rd (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 6,884 | 9,583 | 6,484 | 400 | 0 | 0 | 14,275 | 7:00 AM | 958 | 613 | 11.2 | 1.56 | 8:47 AM | 65 | 0.11 |
| Bedford-Nostrand Avs (![G](/src/mta_od_data/bullets/G.svg)), SB | 6,877 | 8,750 | 3,164 | 3,713 | 0 | 0 | 23,762 | 5:00 PM | 655 | 659 | 10.4 | 0.99 | 6:31 PM | 79 | 0.12 |
| Morgan Av (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 6,871 | 7,643 | 5,736 | 1,135 | 0 | 0 | 61,632 | 8:00 AM | 740 | 556 | 12.4 | 1.33 | 9:20 AM | 31 | 0.06 |
| Morgan Av (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 6,863 | 7,643 | 1,000 | 5,864 | 0 | 0 | 58,599 | 6:00 PM | 740 | 562 | 12.2 | 1.32 | 4:44 PM | 46 | 0.08 |
| Briarwood (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 6,852 | 8,697 | 5,109 | 1,743 | 2,556 | 1,434 | 36,177 | 5:00 AM | 786 | 716 | 9.6 | 1.10 | 5:41 AM | 130 | 0.18 |
| 46 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 6,843 | 9,410 | 1,638 | 5,205 | 9 | 9 | 39,519 | 5:00 PM | 816 | 702 | 9.7 | 1.16 | 5:53 PM | 80 | 0.11 |
| Fulton St (![G](/src/mta_od_data/bullets/G.svg)), Queens | 6,835 | 7,139 | 3,365 | 3,470 | 0 | 0 | 25,084 | 5:00 PM | 603 | 453 | 15.1 | 1.33 | 8:24 AM | 74 | 0.16 |
| Fordham Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), NB | 6,829 | 12,566 | 193 | 6,636 | 224 | 219 | 13,535 | 5:00 PM | 816 | 1,141 | 6.0 | 0.72 | 5:03 PM | 82 | 0.07 |
| Clinton-Washington Avs (![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 6,783 | 7,957 | 5,328 | 1,455 | 0 | 0 | 24,171 | 8:00 AM | 1,225 | 899 | 7.5 | 1.36 | 8:11 AM | 138 | 0.15 |
| 167 St (![4](/src/mta_od_data/bullets/4.svg)), NB | 6,778 | 8,869 | 1,071 | 5,707 | 93 | 47 | 41,948 | 4:00 PM | 744 | 547 | 12.4 | 1.36 | 6:04 PM | 101 | 0.18 |
| 45 St (![R](/src/mta_od_data/bullets/R.svg)), SB | 6,719 | 8,070 | 1,072 | 5,647 | 55 | 55 | 29,522 | 5:00 PM | 762 | 685 | 9.8 | 1.11 | 5:07 PM | 124 | 0.18 |
| 18 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 6,714 | 9,907 | 4,354 | 2,361 | 0 | 0 | 40,581 | 5:00 PM | 753 | 524 | 12.8 | 1.44 | 5:03 PM | 37 | 0.07 |
| 67 Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 6,704 | 9,475 | 2,295 | 4,409 | 0 | 0 | 15,812 | 5:00 PM | 716 | 677 | 9.9 | 1.06 | 5:33 PM | 85 | 0.13 |
| Tremont Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), NB | 6,693 | 11,000 | 658 | 6,034 | 875 | 639 | 22,129 | 5:00 PM | 1,136 | 1,246 | 5.4 | 0.91 | 4:33 PM | 154 | 0.12 |
| 3 Av-138 St (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 6,679 | 9,031 | 5,345 | 1,335 | 185 | 112 | 51,282 | 8:00 AM | 987 | 374 | 17.9 | 2.64 | 8:51 AM | 87 | 0.23 |
| 67 Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 6,650 | 9,370 | 4,531 | 2,119 | 0 | 0 | 11,639 | 7:00 AM | 847 | 694 | 9.6 | 1.22 | 8:52 AM | 59 | 0.08 |
| Bay Ridge Av (![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 6,608 | 8,243 | 6,138 | 470 | 0 | 0 | 18,818 | 8:00 AM | 924 | 687 | 9.6 | 1.34 | 8:56 AM | 112 | 0.16 |
| Rector St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 6,605 | 9,605 | 6,046 | 560 | 0 | 0 | 13,425 | 5:00 PM | 761 | 481 | 13.7 | 1.58 | 3:26 PM | 46 | 0.09 |
| 18 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 6,576 | 9,810 | 2,120 | 4,456 | 0 | 0 | 42,570 | 8:00 AM | 741 | 525 | 12.5 | 1.41 | 8:21 AM | 54 | 0.10 |
| Cathedral Pkwy (110 St) (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 6,563 | 8,062 | 4,939 | 1,624 | 0 | 0 | 20,299 | 8:00 AM | 785 | 832 | 7.9 | 0.94 | 8:43 AM | 72 | 0.09 |
| Winthrop St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 6,526 | 6,947 | 6,220 | 306 | 0 | 0 | 30,678 | 8:00 AM | 794 | 514 | 12.7 | 1.54 | 3:58 PM | 86 | 0.17 |
| Middle Village-Metropolitan Av (![M](/src/mta_od_data/bullets/M.svg)) | 6,525 | 7,599 | 3,372 | 3,153 | 0 | 0 | 0 | 7:00 AM | 694 | 888 | 7.4 | 0.78 | 7:22 AM | 105 | 0.12 |
| Kingsbridge Rd (![4](/src/mta_od_data/bullets/4.svg)), NB | 6,502 | 9,064 | 425 | 6,078 | 0 | 0 | 13,943 | 5:00 PM | 648 | 579 | 11.2 | 1.12 | 6:14 PM | 100 | 0.17 |
| Livonia Av (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 6,471 | 8,631 | 5,119 | 1,352 | 3,720 | 3,720 | 15,155 | 8:00 AM | 706 | 334 | 19.4 | 2.11 | 8:04 AM | 63 | 0.19 |
| Franklin Av (![C](/src/mta_od_data/bullets/C.svg)), Outbound | 6,421 | 8,872 | 3,187 | 3,234 | 3,248 | 3,248 | 20,849 | 6:00 PM | 600 | 729 | 8.8 | 0.82 | 5:08 PM | 58 | 0.08 |
| Coney Island-Stillwell Av (![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), ![D](/src/mta_od_data/bullets/D.svg) | 6,410 | 8,109 | 3,240 | 3,169 | 3,516 | 3,516 | 0 | 8:00 AM | 594 | 1,199 | 5.3 | 0.50 | 8:05 AM | 77 | 0.06 |
| 191 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 6,396 | 8,532 | 5,157 | 1,239 | 0 | 0 | 26,962 | 7:00 AM | 802 | 667 | 9.6 | 1.20 | 8:59 AM | 65 | 0.10 |
| Winthrop St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Flatbush | 6,389 | 6,804 | 329 | 6,060 | 0 | 0 | 28,789 | 6:00 PM | 632 | 517 | 12.3 | 1.22 | 6:04 PM | 70 | 0.13 |
| Clinton-Washington Avs (![C](/src/mta_od_data/bullets/C.svg)), Outbound | 6,372 | 7,472 | 1,300 | 5,072 | 0 | 0 | 22,783 | 6:00 PM | 804 | 900 | 7.1 | 0.89 | 7:02 PM | 98 | 0.11 |
| Hoyt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Outbound | 6,323 | 8,157 | 3,391 | 2,932 | 0 | 0 | 35,550 | 5:00 PM | 736 | 604 | 10.5 | 1.22 | 5:55 PM | 64 | 0.11 |
| 3 Av-138 St (![6](/src/mta_od_data/bullets/6.svg)), NB | 6,315 | 8,542 | 1,298 | 5,017 | 38 | 38 | 48,238 | 5:00 PM | 668 | 360 | 17.5 | 1.86 | 4:51 PM | 53 | 0.15 |
| Eastchester-Dyre Av (![5](/src/mta_od_data/bullets/5.svg)) | 6,304 | 10,081 | 3,254 | 3,050 | 0 | 0 | 0 | 7:00 AM | 623 | 772 | 8.2 | 0.81 | 7:14 AM | 126 | 0.16 |
| Bay Ridge Av (![R](/src/mta_od_data/bullets/R.svg)), Bay Ridge | 6,303 | 7,867 | 448 | 5,854 | 0 | 0 | 17,669 | 6:00 PM | 713 | 688 | 9.2 | 1.04 | 5:12 PM | 133 | 0.19 |
| 169 St (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 6,287 | 8,384 | 6,198 | 89 | 0 | 0 | 13,715 | 7:00 AM | 749 | 679 | 9.3 | 1.10 | 5:17 AM | 65 | 0.10 |
| Rockaway Blvd (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 6,274 | 8,701 | 5,329 | 945 | 644 | 372 | 21,060 | 7:00 AM | 841 | 731 | 8.6 | 1.15 | 5:15 AM | 130 | 0.18 |
| Junius St (![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 6,264 | 8,148 | 4,628 | 1,636 | 4,161 | 4,161 | 7,658 | 7:00 AM | 622 | 547 | 11.4 | 1.14 | 8:38 AM | 67 | 0.12 |
| Junius St (![3](/src/mta_od_data/bullets/3.svg)), New Lots | 6,183 | 8,150 | 1,802 | 4,381 | 4,525 | 4,525 | 6,954 | 4:00 PM | 593 | 478 | 12.9 | 1.24 | 5:13 PM | 89 | 0.19 |
| Cathedral Pkwy (110 St) (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 6,168 | 7,573 | 1,495 | 4,673 | 0 | 0 | 20,743 | 5:00 PM | 643 | 832 | 7.4 | 0.77 | 5:57 PM | 55 | 0.07 |
| 167 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 6,134 | 9,384 | 5,481 | 653 | 0 | 0 | 26,151 | 7:00 AM | 697 | 1,281 | 4.8 | 0.54 | 7:35 AM | 103 | 0.08 |
| Coney Island-Stillwell Av (![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), ![F](/src/mta_od_data/bullets/F.svg) | 6,074 | 7,440 | 3,689 | 2,385 | 2,718 | 2,718 | 0 | 7:00 AM | 610 | 1,270 | 4.8 | 0.48 | 7:27 AM | 107 | 0.08 |
| Rector St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 6,067 | 8,851 | 310 | 5,758 | 0 | 0 | 12,484 | 8:00 AM | 620 | 527 | 11.5 | 1.18 | 8:38 AM | 56 | 0.11 |
| Bay Pkwy (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 6,029 | 8,290 | 5,351 | 678 | 6 | 6 | 6,712 | 7:00 AM | 831 | 1,003 | 6.0 | 0.83 | 8:39 AM | 96 | 0.10 |
| Wakefield-241 St (![2](/src/mta_od_data/bullets/2.svg)) | 6,009 | 8,926 | 3,146 | 2,862 | 0 | 0 | 0 | 7:00 AM | 592 | 685 | 8.8 | 0.86 | 7:17 AM | 101 | 0.15 |
| 169 St (![F](/src/mta_od_data/bullets/F.svg)), Jamaica | 5,995 | 7,998 | 95 | 5,900 | 0 | 0 | 13,321 | 5:00 PM | 712 | 666 | 9.0 | 1.07 | 5:16 PM | 72 | 0.11 |
| 167 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), NB | 5,987 | 9,165 | 629 | 5,358 | 0 | 0 | 26,509 | 6:00 PM | 594 | 1,272 | 4.7 | 0.47 | 6:01 PM | 99 | 0.08 |
| Kingston-Throop Avs (![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 5,967 | 7,568 | 4,691 | 1,276 | 0 | 0 | 17,749 | 8:00 AM | 782 | 868 | 6.9 | 0.90 | 8:06 AM | 82 | 0.09 |
| Montrose Av (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 5,952 | 7,055 | 4,876 | 1,076 | 0 | 0 | 66,293 | 8:00 AM | 867 | 556 | 10.7 | 1.56 | 8:25 AM | 34 | 0.06 |
| Gates Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Manhattan | 5,945 | 7,914 | 4,289 | 1,656 | 26 | 26 | 16,799 | 8:00 AM | 812 | 498 | 12.0 | 1.63 | 8:50 AM | 141 | 0.28 |
| Montrose Av (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 5,942 | 7,031 | 987 | 4,955 | 0 | 0 | 63,476 | 6:00 PM | 690 | 557 | 10.7 | 1.24 | 4:42 PM | 38 | 0.07 |
| Parsons Blvd (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 5,932 | 7,320 | 5,552 | 380 | 246 | 124 | 20,553 | 7:00 AM | 939 | 882 | 6.7 | 1.06 | 7:52 AM | 83 | 0.09 |
| Chambers St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Brooklyn | 5,893 | 8,321 | 3,798 | 2,095 | 2,794 | 2,794 | 11,827 | 5:00 PM | 663 | 660 | 8.9 | 1.01 | 5:54 PM | 72 | 0.11 |
| Bay Pkwy (![D](/src/mta_od_data/bullets/D.svg)), SB | 5,877 | 8,082 | 654 | 5,223 | 13 | 9 | 6,538 | 6:00 PM | 693 | 989 | 5.9 | 0.70 | 5:23 PM | 113 | 0.11 |
| Hoyt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 5,877 | 7,629 | 2,578 | 3,299 | 0 | 0 | 38,210 | 8:00 AM | 629 | 607 | 9.7 | 1.04 | 8:44 AM | 41 | 0.07 |
| Newkirk Av-Little Haiti (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 5,875 | 7,698 | 5,685 | 190 | 0 | 0 | 14,934 | 7:00 AM | 884 | 514 | 11.4 | 1.72 | 8:01 AM | 83 | 0.16 |
| Parsons Blvd (![F](/src/mta_od_data/bullets/F.svg)), Jamaica | 5,847 | 7,287 | 517 | 5,330 | 459 | 231 | 19,249 | 5:00 PM | 680 | 861 | 6.8 | 0.79 | 2:53 PM | 115 | 0.13 |
| Rockaway Blvd (![A](/src/mta_od_data/bullets/A.svg)), Outbound | 5,825 | 8,056 | 691 | 5,134 | 100 | 100 | 18,696 | 5:00 PM | 729 | 721 | 8.1 | 1.01 | 4:55 PM | 83 | 0.12 |
| Grand St (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 5,824 | 6,907 | 1,086 | 4,737 | 0 | 0 | 67,344 | 5:00 PM | 603 | 560 | 10.4 | 1.08 | 4:41 PM | 39 | 0.07 |
| Simpson St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 5,801 | 8,333 | 1,282 | 4,519 | 0 | 0 | 34,769 | 5:00 PM | 599 | 469 | 12.4 | 1.28 | 4:53 PM | 75 | 0.16 |
| Northern Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 5,796 | 7,106 | 3,828 | 1,969 | 3 | 3 | 30,838 | 8:00 AM | 806 | 687 | 8.4 | 1.17 | 7:07 AM | 61 | 0.09 |
| 36 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Manhattan | 5,763 | 7,220 | 5,216 | 547 | 0 | 0 | 40,944 | 8:00 AM | 744 | 590 | 9.8 | 1.26 | 8:56 AM | 74 | 0.12 |
| 170 St (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 5,754 | 8,430 | 4,781 | 973 | 0 | 0 | 40,987 | 7:00 AM | 773 | 580 | 9.9 | 1.33 | 8:56 AM | 51 | 0.09 |
| Simpson St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 5,745 | 8,226 | 4,585 | 1,160 | 0 | 0 | 37,466 | 7:00 AM | 639 | 453 | 12.7 | 1.41 | 8:59 AM | 58 | 0.13 |
| Bay Pkwy (![N](/src/mta_od_data/bullets/N.svg)), Manhattan | 5,724 | 7,028 | 5,003 | 721 | 0 | 0 | 11,735 | 8:00 AM | 817 | 607 | 9.4 | 1.35 | 8:50 AM | 101 | 0.17 |
| Halsey St (![J](/src/mta_od_data/bullets/J.svg)), Manhattan | 5,711 | 7,788 | 3,761 | 1,950 | 37 | 37 | 15,038 | 8:00 AM | 745 | 493 | 11.6 | 1.51 | 8:10 AM | 98 | 0.20 |
| 36 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Astoria | 5,695 | 7,171 | 485 | 5,211 | 0 | 0 | 40,122 | 5:00 PM | 618 | 592 | 9.6 | 1.04 | 5:32 PM | 67 | 0.11 |
| 52 St (![7](/src/mta_od_data/bullets/7.svg)) | 5,689 | 8,331 | 2,892 | 2,797 | 0 | 0 | 85,268 | 8:00 AM | 558 | 464 | 12.3 | 1.20 | 5:48 PM | 25 | 0.05 |
| 191 St (![1](/src/mta_od_data/bullets/1.svg)), The Bronx | 5,676 | 7,611 | 988 | 4,688 | 0 | 0 | 26,405 | 5:00 PM | 591 | 857 | 6.6 | 0.69 | 3:47 PM | 54 | 0.06 |
| 3 Av (![L](/src/mta_od_data/bullets/L.svg)), West Side | 5,623 | 5,823 | 2,502 | 3,121 | 0 | 0 | 108,973 | 8:00 AM | 488 | 555 | 10.1 | 0.88 | 9:19 AM | 25 | 0.04 |
| Avenue U (![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 5,616 | 7,639 | 4,678 | 939 | 0 | 0 | 12,925 | 8:00 AM | 783 | 501 | 11.2 | 1.56 | 8:50 AM | 92 | 0.18 |
| Mosholu Pkwy (![4](/src/mta_od_data/bullets/4.svg)), Woodlawn | 5,612 | 8,959 | 59 | 5,553 | 0 | 0 | 4,925 | 4:00 PM | 540 | 836 | 6.7 | 0.65 | 4:59 PM | 118 | 0.14 |
| Dyckman St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 5,607 | 7,013 | 4,870 | 737 | 0 | 0 | 23,331 | 8:00 AM | 654 | 578 | 9.7 | 1.13 | 8:58 AM | 66 | 0.11 |
| Mosholu Pkwy (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 5,607 | 8,947 | 5,546 | 61 | 0 | 0 | 5,123 | 7:00 AM | 690 | 831 | 6.7 | 0.83 | 3:47 PM | 83 | 0.10 |
| Grand St (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 5,606 | 6,656 | 4,524 | 1,082 | 0 | 0 | 70,086 | 8:00 AM | 648 | 571 | 9.8 | 1.14 | 7:08 AM | 28 | 0.05 |
| 170 St (![4](/src/mta_od_data/bullets/4.svg)), NB | 5,576 | 8,176 | 965 | 4,611 | 0 | 0 | 38,020 | 4:00 PM | 610 | 549 | 10.2 | 1.11 | 6:06 PM | 79 | 0.14 |
| Bay Pkwy (![N](/src/mta_od_data/bullets/N.svg)), Coney Island | 5,563 | 6,831 | 680 | 4,883 | 0 | 0 | 11,801 | 6:00 PM | 686 | 675 | 8.2 | 1.02 | 5:20 PM | 105 | 0.16 |
| Gates Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Outbound | 5,559 | 7,422 | 1,609 | 3,950 | 26 | 26 | 16,345 | 6:00 PM | 678 | 498 | 11.2 | 1.36 | 5:50 PM | 116 | 0.23 |
| Broad St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 5,522 | 8,810 | 0 | 5,522 | 0 | 0 | 0 | 8:00 AM | 964 | 771 | 7.2 | 1.25 | 9:14 AM | 158 | 0.21 |
| Fort Hamilton Pkwy (![N](/src/mta_od_data/bullets/N.svg)), Manhattan | 5,515 | 4,635 | 4,375 | 1,140 | 0 | 0 | 23,428 | 8:00 AM | 799 | 668 | 8.3 | 1.20 | 8:57 AM | 96 | 0.14 |
| Franklin St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 5,473 | 6,027 | 1,367 | 4,106 | 2 | 2 | 22,733 | 8:00 AM | 673 | 525 | 10.4 | 1.28 | 8:32 AM | 60 | 0.11 |
| Franklin St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 5,473 | 5,958 | 3,981 | 1,492 | 2 | 2 | 22,142 | 5:00 PM | 646 | 524 | 10.4 | 1.23 | 5:04 PM | 34 | 0.06 |
| Northern Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 5,467 | 6,719 | 1,812 | 3,656 | 3 | 3 | 37,501 | 5:00 PM | 643 | 690 | 7.9 | 0.93 | 5:22 PM | 54 | 0.08 |
| Newkirk Av-Little Haiti (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Flatbush | 5,409 | 7,089 | 161 | 5,248 | 0 | 0 | 14,181 | 6:00 PM | 665 | 512 | 10.6 | 1.30 | 6:11 PM | 77 | 0.15 |
| Fort Hamilton Pkwy (![N](/src/mta_od_data/bullets/N.svg)), Coney Island | 5,366 | 4,518 | 1,160 | 4,206 | 0 | 0 | 23,446 | 6:00 PM | 620 | 1,200 | 4.5 | 0.52 | 4:38 PM | 93 | 0.08 |
| Avenue U (![Q](/src/mta_od_data/bullets/Q.svg)), SB | 5,363 | 7,309 | 899 | 4,464 | 0 | 0 | 17,765 | 5:00 PM | 641 | 445 | 12.0 | 1.44 | 5:53 PM | 98 | 0.22 |
| Pelham Pkwy (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 5,355 | 8,711 | 1,034 | 4,321 | 0 | 0 | 17,070 | 5:00 PM | 635 | 632 | 8.5 | 1.00 | 4:46 PM | 89 | 0.14 |
| Clinton-Washington Avs (![G](/src/mta_od_data/bullets/G.svg)), Queens | 5,337 | 5,933 | 2,345 | 2,993 | 0 | 0 | 25,457 | 5:00 PM | 549 | 577 | 9.3 | 0.95 | 6:07 PM | 62 | 0.11 |
| Nostrand Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Outbound C | 5,330 | 6,758 | 780 | 4,550 | 911 | 911 | 19,486 | 11:00 PM | 431 | 1,348 | 4.0 | 0.32 | 3:15 PM | 66 | 0.05 |
| 116 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 5,305 | 7,656 | 3,437 | 1,867 | 6 | 6 | 18,486 | 8:00 AM | 587 | 836 | 6.3 | 0.70 | 8:42 AM | 46 | 0.05 |
| 79 St (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 5,302 | 6,667 | 4,620 | 682 | 0 | 0 | 18,699 | 7:00 AM | 879 | 646 | 8.2 | 1.36 | 8:43 AM | 92 | 0.14 |
| Dyckman St (![A](/src/mta_od_data/bullets/A.svg)), Downtown | 5,284 | 7,418 | 5,282 | 2 | 4 | 2 | 6,924 | 8:00 AM | 700 | 817 | 6.5 | 0.86 | 7:45 AM | 84 | 0.10 |
| Pelham Pkwy (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 5,249 | 8,483 | 4,324 | 925 | 0 | 0 | 18,631 | 7:00 AM | 665 | 681 | 7.7 | 0.98 | 8:47 AM | 67 | 0.10 |
| 116 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 5,232 | 7,544 | 1,915 | 3,317 | 6 | 6 | 18,921 | 5:00 PM | 535 | 836 | 6.3 | 0.64 | 5:47 PM | 54 | 0.06 |
| Kingston-Throop Avs (![C](/src/mta_od_data/bullets/C.svg)), Outbound | 5,232 | 6,645 | 1,010 | 4,222 | 0 | 0 | 16,044 | 6:00 PM | 589 | 925 | 5.7 | 0.64 | 5:11 PM | 81 | 0.09 |
| Prospect Av (![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 5,214 | 6,501 | 4,188 | 1,026 | 22 | 22 | 38,732 | 8:00 AM | 769 | 692 | 7.5 | 1.11 | 8:59 AM | 87 | 0.13 |
| Morrison Av-Soundview (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 5,175 | 7,368 | 4,483 | 692 | 0 | 0 | 15,243 | 7:00 AM | 833 | 588 | 8.8 | 1.42 | 7:32 AM | 96 | 0.16 |
| Broad St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Brooklyn | 5,174 | 8,251 | 5,174 | 0 | 0 | 0 | 0 | 5:00 PM | 960 | 766 | 6.8 | 1.25 | 6:00 PM | 136 | 0.18 |
| Elder Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 5,173 | 7,172 | 4,640 | 533 | 0 | 0 | 19,192 | 7:00 AM | 754 | 562 | 9.2 | 1.34 | 7:33 AM | 99 | 0.18 |
| Dyckman St (![1](/src/mta_od_data/bullets/1.svg)), The Bronx | 5,166 | 6,483 | 754 | 4,413 | 0 | 0 | 22,980 | 4:00 PM | 570 | 472 | 10.9 | 1.21 | 4:13 PM | 54 | 0.11 |
| 174 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 5,145 | 7,451 | 4,102 | 1,043 | 226 | 116 | 32,179 | 7:00 AM | 605 | 490 | 10.5 | 1.24 | 9:05 AM | 126 | 0.26 |
| 79 St (![D](/src/mta_od_data/bullets/D.svg)), SB | 5,133 | 6,456 | 671 | 4,463 | 0 | 0 | 18,220 | 5:00 PM | 709 | 641 | 8.0 | 1.10 | 5:19 PM | 103 | 0.16 |
| Cortelyou Rd (![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 5,122 | 6,666 | 4,225 | 897 | 0 | 0 | 22,182 | 8:00 AM | 729 | 572 | 9.0 | 1.28 | 8:29 AM | 81 | 0.14 |
| 135 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 5,093 | 6,850 | 3,557 | 1,536 | 438 | 393 | 20,163 | 8:00 AM | 546 | 643 | 7.9 | 0.85 | 5:08 PM | 66 | 0.10 |
| Dyckman St (![A](/src/mta_od_data/bullets/A.svg)), Uptown | 5,089 | 7,149 | 13 | 5,076 | 0 | 0 | 6,561 | 5:00 PM | 573 | 801 | 6.4 | 0.72 | 6:05 PM | 72 | 0.09 |
| Bedford Park Blvd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 5,059 | 7,844 | 4,807 | 253 | 396 | 198 | 4,587 | 7:00 AM | 772 | 1,032 | 4.9 | 0.75 | 7:08 AM | 90 | 0.09 |
| Nostrand Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Manhattan C | 5,041 | 6,359 | 4,318 | 723 | 778 | 778 | 21,716 | 9:00 AM | 448 | 1,301 | 3.9 | 0.34 | 5:45 PM | 79 | 0.06 |
| Prospect Av (![R](/src/mta_od_data/bullets/R.svg)), SB | 5,036 | 6,261 | 977 | 4,059 | 22 | 22 | 35,512 | 5:00 PM | 659 | 685 | 7.4 | 0.96 | 5:01 PM | 70 | 0.10 |
| Sutter Av-Rutland Rd (![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 5,017 | 7,088 | 4,339 | 678 | 15 | 15 | 16,467 | 7:00 AM | 682 | 485 | 10.3 | 1.41 | 8:02 AM | 112 | 0.23 |
| Kosciuszko St (![J](/src/mta_od_data/bullets/J.svg)), Manhattan | 5,014 | 6,114 | 3,844 | 1,171 | 19 | 19 | 19,793 | 8:00 AM | 695 | 496 | 10.1 | 1.40 | 8:13 AM | 92 | 0.19 |
| 135 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 5,006 | 6,731 | 1,591 | 3,415 | 354 | 351 | 17,685 | 5:00 PM | 463 | 642 | 7.8 | 0.72 | 3:32 PM | 36 | 0.06 |
| 18 Av (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 4,990 | 6,590 | 4,511 | 479 | 0 | 0 | 14,870 | 7:00 AM | 809 | 646 | 7.7 | 1.25 | 8:24 AM | 84 | 0.13 |
| 69 St (![7](/src/mta_od_data/bullets/7.svg)) | 4,980 | 6,490 | 2,511 | 2,469 | 0 | 0 | 80,102 | 5:00 PM | 439 | 602 | 8.3 | 0.73 | 5:07 PM | 22 | 0.04 |
| 9 Av (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 4,965 | 5,921 | 4,248 | 717 | 0 | 0 | 28,234 | 8:00 AM | 692 | 1,160 | 4.3 | 0.60 | 8:38 AM | 93 | 0.08 |
| Fort Hamilton Pkwy (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), NB | 4,958 | 6,286 | 4,691 | 267 | 0 | 0 | 21,701 | 8:00 AM | 861 | 605 | 8.2 | 1.42 | 8:33 AM | 68 | 0.11 |
| 207 St (![1](/src/mta_od_data/bullets/1.svg)), The Bronx | 4,957 | 6,662 | 638 | 4,319 | 0 | 0 | 19,415 | 5:00 PM | 489 | 453 | 10.9 | 1.08 | 3:50 PM | 49 | 0.11 |
| Van Siclen Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 4,953 | 5,651 | 2,572 | 2,381 | 4 | 2 | 45,087 | 7:00 AM | 504 | 768 | 6.5 | 0.66 | 7:38 AM | 64 | 0.08 |
| New Utrecht Av (![N](/src/mta_od_data/bullets/N.svg)), Manhattan | 4,948 | 5,835 | 3,461 | 1,487 | 2,634 | 2,634 | 21,107 | 7:00 AM | 596 | 738 | 6.7 | 0.81 | 7:28 AM | 68 | 0.09 |
| Clinton-Washington Avs (![G](/src/mta_od_data/bullets/G.svg)), SB | 4,938 | 5,518 | 2,782 | 2,156 | 0 | 0 | 25,120 | 8:00 AM | 588 | 577 | 8.6 | 1.02 | 8:23 AM | 44 | 0.08 |
| Elder Av (![6](/src/mta_od_data/bullets/6.svg)), NB | 4,925 | 6,817 | 479 | 4,446 | 0 | 0 | 16,272 | 5:00 PM | 608 | 564 | 8.7 | 1.08 | 4:01 PM | 65 | 0.12 |
| Prospect Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 4,899 | 7,372 | 4,096 | 803 | 0 | 0 | 42,890 | 7:00 AM | 590 | 463 | 10.6 | 1.27 | 7:57 AM | 57 | 0.12 |
| 9 Av (![D](/src/mta_od_data/bullets/D.svg)), SB | 4,885 | 5,832 | 712 | 4,173 | 41 | 21 | 27,124 | 5:00 PM | 569 | 1,093 | 4.5 | 0.52 | 6:31 PM | 89 | 0.08 |
| Parkside Av (![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 4,883 | 5,604 | 4,254 | 629 | 0 | 0 | 32,822 | 8:00 AM | 711 | 724 | 6.7 | 0.98 | 8:33 AM | 77 | 0.11 |
| Seneca Av (![M](/src/mta_od_data/bullets/M.svg)) | 4,868 | 6,748 | 2,533 | 2,336 | 0 | 0 | 22,681 | 5:00 PM | 435 | 868 | 5.6 | 0.50 | 7:28 AM | 59 | 0.07 |
| New Utrecht Av (![N](/src/mta_od_data/bullets/N.svg)), Coney Island | 4,837 | 5,693 | 1,294 | 3,543 | 2,395 | 2,395 | 21,064 | 5:00 PM | 533 | 584 | 8.3 | 0.91 | 5:25 PM | 70 | 0.12 |
| Lafayette Av (![C](/src/mta_od_data/bullets/C.svg)), Outbound | 4,823 | 5,622 | 1,764 | 3,059 | 0 | 0 | 26,091 | 6:00 PM | 559 | 781 | 6.2 | 0.72 | 7:00 PM | 64 | 0.08 |
| Avenue M (![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 4,819 | 5,941 | 3,460 | 1,359 | 0 | 0 | 14,389 | 8:00 AM | 668 | 477 | 10.1 | 1.40 | 8:55 AM | 58 | 0.12 |
| Canal St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 4,818 | 7,763 | 3,658 | 1,160 | 8 | 8 | 24,963 | 5:00 PM | 684 | 526 | 9.2 | 1.30 | 5:05 PM | 36 | 0.07 |
| Kings Hwy (![N](/src/mta_od_data/bullets/N.svg)), Manhattan | 4,816 | 4,621 | 4,313 | 503 | 0 | 0 | 8,142 | 7:00 AM | 775 | 521 | 9.2 | 1.49 | 8:48 AM | 96 | 0.18 |
| Canal St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 4,815 | 7,844 | 1,011 | 3,804 | 8 | 8 | 25,828 | 8:00 AM | 581 | 498 | 9.7 | 1.17 | 8:31 AM | 54 | 0.11 |
| Kingsbridge Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 4,815 | 8,501 | 4,712 | 103 | 0 | 0 | 9,290 | 7:00 AM | 777 | 1,148 | 4.2 | 0.68 | 7:10 AM | 87 | 0.08 |
| 18 Av (![D](/src/mta_od_data/bullets/D.svg)), SB | 4,813 | 6,356 | 432 | 4,381 | 0 | 0 | 14,510 | 5:00 PM | 685 | 691 | 7.0 | 0.99 | 5:21 PM | 100 | 0.15 |
| Fort Hamilton Pkwy (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), SB | 4,813 | 6,096 | 190 | 4,624 | 0 | 0 | 19,898 | 5:00 PM | 642 | 664 | 7.3 | 0.97 | 5:33 PM | 60 | 0.09 |
| Cortelyou Rd (![Q](/src/mta_od_data/bullets/Q.svg)), SB | 4,812 | 6,261 | 853 | 3,959 | 0 | 0 | 25,719 | 6:00 PM | 563 | 560 | 8.6 | 1.01 | 4:56 PM | 79 | 0.14 |
| Classon Av (![G](/src/mta_od_data/bullets/G.svg)), Queens | 4,807 | 5,995 | 2,342 | 2,466 | 0 | 0 | 25,336 | 8:00 AM | 479 | 665 | 7.2 | 0.72 | 5:59 PM | 52 | 0.08 |
| Kosciuszko St (![J](/src/mta_od_data/bullets/J.svg)), Outbound | 4,803 | 5,870 | 1,175 | 3,627 | 19 | 19 | 18,661 | 6:00 PM | 578 | 497 | 9.7 | 1.16 | 6:04 PM | 93 | 0.19 |
| Halsey St (![J](/src/mta_od_data/bullets/J.svg)), Outbound | 4,743 | 6,489 | 1,612 | 3,131 | 37 | 37 | 14,747 | 5:00 PM | 552 | 494 | 9.6 | 1.12 | 5:56 PM | 95 | 0.19 |
| Prospect Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 4,742 | 7,162 | 875 | 3,867 | 0 | 0 | 39,877 | 4:00 PM | 484 | 465 | 10.2 | 1.04 | 5:33 PM | 63 | 0.14 |
| Avenue M (![Q](/src/mta_od_data/bullets/Q.svg)), SB | 4,721 | 5,823 | 1,363 | 3,358 | 0 | 0 | 19,698 | 5:00 PM | 516 | 408 | 11.6 | 1.27 | 7:38 AM | 67 | 0.16 |
| 207 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 4,717 | 6,306 | 4,228 | 490 | 0 | 0 | 19,841 | 7:00 AM | 525 | 513 | 9.2 | 1.02 | 8:56 AM | 55 | 0.11 |
| Castle Hill Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 4,711 | 6,889 | 4,369 | 342 | 1 | 1 | 13,402 | 7:00 AM | 768 | 622 | 7.6 | 1.23 | 8:52 AM | 91 | 0.15 |
| 77 St (![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 4,707 | 6,101 | 4,654 | 53 | 0 | 0 | 14,634 | 7:00 AM | 725 | 680 | 6.9 | 1.07 | 7:23 AM | 89 | 0.13 |
| Kingsbridge Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), NB | 4,677 | 8,266 | 112 | 4,565 | 0 | 0 | 9,163 | 5:00 PM | 581 | 1,149 | 4.1 | 0.51 | 4:38 PM | 60 | 0.05 |
| Fulton St (![G](/src/mta_od_data/bullets/G.svg)), SB | 4,659 | 4,903 | 2,179 | 2,480 | 0 | 0 | 25,422 | 8:00 AM | 454 | 435 | 10.7 | 1.04 | 8:11 AM | 54 | 0.12 |
| Bedford Park Blvd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), NB | 4,654 | 7,122 | 105 | 4,549 | 92 | 46 | 4,726 | 5:00 PM | 540 | 1,043 | 4.5 | 0.52 | 4:40 PM | 54 | 0.05 |
| Rector St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 4,653 | 7,650 | 3,009 | 1,644 | 0 | 0 | 17,121 | 8:00 AM | 551 | 675 | 6.9 | 0.82 | 9:42 AM | 43 | 0.06 |
| 174 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 4,652 | 6,733 | 937 | 3,715 | 6 | 6 | 30,084 | 4:00 PM | 493 | 447 | 10.4 | 1.10 | 4:57 PM | 63 | 0.14 |
| Kings Hwy (![N](/src/mta_od_data/bullets/N.svg)), Coney Island | 4,642 | 4,451 | 484 | 4,158 | 33 | 17 | 8,323 | 5:00 PM | 597 | 544 | 8.5 | 1.10 | 5:31 PM | 96 | 0.18 |
| Parkside Av (![Q](/src/mta_od_data/bullets/Q.svg)), SB | 4,637 | 5,324 | 587 | 4,051 | 0 | 0 | 36,639 | 5:00 PM | 582 | 577 | 8.0 | 1.01 | 5:59 PM | 74 | 0.13 |
| West Farms Sq-E Tremont Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 4,636 | 7,545 | 3,611 | 1,025 | 168 | 168 | 29,611 | 7:00 AM | 407 | 544 | 8.5 | 0.75 | 8:53 AM | 45 | 0.08 |
| Morrison Av-Soundview (![6](/src/mta_od_data/bullets/6.svg)), NB | 4,628 | 6,602 | 508 | 4,120 | 0 | 0 | 12,630 | 5:00 PM | 561 | 539 | 8.6 | 1.04 | 4:02 PM | 71 | 0.13 |
| Sterling St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 4,602 | 5,835 | 4,249 | 353 | 0 | 0 | 36,545 | 8:00 AM | 704 | 512 | 9.0 | 1.37 | 8:08 AM | 68 | 0.13 |
| 36 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 4,571 | 6,872 | 1,643 | 2,928 | 1,127 | 664 | 46,570 | 10:00 PM | 436 | 791 | 5.8 | 0.55 | 10:43 PM | 56 | 0.07 |
| Ralph Av (![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 4,550 | 6,539 | 3,693 | 857 | 0 | 0 | 13,677 | 8:00 AM | 545 | 611 | 7.4 | 0.89 | 7:20 AM | 80 | 0.13 |
| Sutter Av-Rutland Rd (![3](/src/mta_od_data/bullets/3.svg)), New Lots | 4,523 | 6,417 | 641 | 3,882 | 15 | 15 | 14,992 | 4:00 PM | 496 | 498 | 9.1 | 1.00 | 5:08 PM | 99 | 0.20 |
| Harlem-148 St (![3](/src/mta_od_data/bullets/3.svg)) | 4,508 | 7,309 | 2,349 | 2,159 | 0 | 0 | 0 | 7:00 AM | 422 | 1,118 | 4.0 | 0.38 | 7:49 AM | 66 | 0.06 |
| 62 St (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 4,503 | 5,390 | 2,086 | 2,417 | 2,718 | 2,718 | 23,759 | 7:00 AM | 495 | 842 | 5.3 | 0.59 | 8:31 AM | 39 | 0.05 |
| Norwood Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 4,503 | 7,312 | 2,248 | 2,255 | 85 | 43 | 41,021 | 7:00 AM | 458 | 750 | 6.0 | 0.61 | 7:48 AM | 66 | 0.09 |
| Rockaway Av (![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 4,471 | 6,132 | 3,327 | 1,145 | 0 | 0 | 11,208 | 8:00 AM | 500 | 796 | 5.6 | 0.63 | 7:18 AM | 67 | 0.08 |
| East 105 St (![L](/src/mta_od_data/bullets/L.svg)) | 4,463 | 7,263 | 2,292 | 2,172 | 81 | 40 | 22,082 | 7:00 AM | 449 | 469 | 9.5 | 0.96 | 6:18 AM | 33 | 0.07 |
| 77 St (![R](/src/mta_od_data/bullets/R.svg)), Bay Ridge | 4,443 | 5,762 | 53 | 4,390 | 0 | 0 | 13,727 | 6:00 PM | 572 | 679 | 6.5 | 0.84 | 5:14 PM | 107 | 0.16 |
| Avenue J (![Q](/src/mta_od_data/bullets/Q.svg)), SB | 4,437 | 6,023 | 1,353 | 3,085 | 0 | 0 | 21,703 | 5:00 PM | 515 | 418 | 10.6 | 1.23 | 6:07 PM | 55 | 0.13 |
| Castle Hill Av (![6](/src/mta_od_data/bullets/6.svg)), Pelham Bay | 4,431 | 6,477 | 345 | 4,086 | 1 | 1 | 12,483 | 5:00 PM | 549 | 576 | 7.7 | 0.95 | 4:15 PM | 77 | 0.13 |
| Briarwood (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Jamaica | 4,412 | 5,620 | 596 | 3,816 | 312 | 312 | 35,701 | 5:00 PM | 530 | 709 | 6.2 | 0.75 | 5:08 PM | 53 | 0.07 |
| 138 St-Grand Concourse (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 4,409 | 5,090 | 2,505 | 1,904 | 1,079 | 886 | 77,316 | 4:00 PM | 417 | 609 | 7.2 | 0.68 | 8:45 PM | 83 | 0.14 |
| West Farms Sq-E Tremont Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 4,402 | 7,192 | 1,046 | 3,356 | 168 | 168 | 27,665 | 4:00 PM | 434 | 717 | 6.1 | 0.61 | 4:59 PM | 52 | 0.07 |
| 176 St (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 4,397 | 5,961 | 3,832 | 565 | 0 | 0 | 35,553 | 7:00 AM | 568 | 600 | 7.3 | 0.95 | 8:53 AM | 41 | 0.07 |
| 170 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 4,395 | 7,562 | 3,814 | 581 | 0 | 0 | 22,989 | 7:00 AM | 491 | 1,346 | 3.3 | 0.37 | 7:33 AM | 73 | 0.05 |
| Avenue J (![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 4,394 | 5,965 | 3,135 | 1,259 | 0 | 0 | 16,589 | 8:00 AM | 566 | 372 | 11.8 | 1.52 | 8:57 AM | 57 | 0.15 |
| Sterling St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Flatbush | 4,382 | 5,558 | 339 | 4,043 | 0 | 0 | 34,510 | 6:00 PM | 569 | 511 | 8.6 | 1.11 | 6:03 PM | 63 | 0.12 |
| Gun Hill Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 4,379 | 7,175 | 3,954 | 425 | 5 | 5 | 11,339 | 7:00 AM | 595 | 804 | 5.4 | 0.74 | 8:42 AM | 52 | 0.06 |
| Classon Av (![G](/src/mta_od_data/bullets/G.svg)), SB | 4,373 | 5,472 | 2,362 | 2,011 | 0 | 0 | 24,915 | 8:00 AM | 477 | 664 | 6.6 | 0.72 | 6:07 PM | 46 | 0.07 |
| Rector St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 4,330 | 7,117 | 1,558 | 2,772 | 0 | 0 | 17,800 | 5:00 PM | 478 | 673 | 6.4 | 0.71 | 4:40 PM | 53 | 0.08 |
| Lafayette Av (![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 4,284 | 5,002 | 2,713 | 1,571 | 0 | 0 | 27,928 | 8:00 AM | 529 | 853 | 5.0 | 0.62 | 8:13 AM | 45 | 0.05 |
| 18 Av (![N](/src/mta_od_data/bullets/N.svg)), Manhattan | 4,275 | 3,927 | 3,640 | 635 | 0 | 0 | 18,954 | 7:00 AM | 578 | 526 | 8.1 | 1.10 | 8:53 AM | 64 | 0.12 |
| Myrtle-Willoughby Avs (![G](/src/mta_od_data/bullets/G.svg)), SB | 4,250 | 6,056 | 1,825 | 2,425 | 0 | 0 | 25,650 | 5:00 PM | 427 | 643 | 6.6 | 0.66 | 5:42 PM | 44 | 0.07 |
| 18 Av (![N](/src/mta_od_data/bullets/N.svg)), Coney Island | 4,221 | 3,891 | 618 | 3,603 | 0 | 0 | 18,755 | 5:00 PM | 543 | 502 | 8.4 | 1.08 | 5:17 PM | 73 | 0.14 |
| Myrtle-Willoughby Avs (![G](/src/mta_od_data/bullets/G.svg)), Queens | 4,202 | 5,973 | 2,511 | 1,691 | 0 | 0 | 26,800 | 8:00 AM | 464 | 642 | 6.5 | 0.72 | 8:20 AM | 47 | 0.07 |
| Bedford Park Blvd-Lehman College (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 4,194 | 5,551 | 4,100 | 94 | 0 | 0 | 10,574 | 3:00 PM | 514 | 599 | 7.0 | 0.86 | 3:11 PM | 55 | 0.09 |
| Atlantic Av (![L](/src/mta_od_data/bullets/L.svg)) | 4,189 | 3,379 | 2,200 | 1,988 | 201 | 101 | 41,256 | 7:00 AM | 467 | 728 | 5.8 | 0.64 | 7:36 AM | 33 | 0.05 |
| Jackson Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 4,184 | 5,583 | 3,487 | 697 | 0 | 0 | 46,289 | 8:00 AM | 541 | 484 | 8.6 | 1.12 | 7:59 AM | 48 | 0.10 |
| 183 St (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 4,168 | 6,071 | 3,812 | 357 | 0 | 0 | 26,827 | 7:00 AM | 555 | 640 | 6.5 | 0.87 | 8:50 AM | 42 | 0.07 |
| Gun Hill Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 4,167 | 6,853 | 507 | 3,660 | 46 | 25 | 10,415 | 4:00 PM | 452 | 806 | 5.2 | 0.56 | 4:52 PM | 70 | 0.09 |
| Broadway (![G](/src/mta_od_data/bullets/G.svg)), SB | 4,156 | 5,060 | 1,426 | 2,730 | 0 | 0 | 27,034 | 8:00 AM | 424 | 678 | 6.1 | 0.63 | 8:02 AM | 42 | 0.06 |
| Woodhaven Blvd (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Manhattan | 4,138 | 4,944 | 2,303 | 1,835 | 72 | 57 | 17,411 | 7:00 AM | 452 | 446 | 9.3 | 1.01 | 7:08 PM | 34 | 0.08 |
| Jackson Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 4,104 | 5,493 | 756 | 3,348 | 0 | 0 | 42,989 | 5:00 PM | 412 | 506 | 8.1 | 0.81 | 5:31 PM | 55 | 0.11 |
| 138 St-Grand Concourse (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 4,095 | 4,683 | 1,792 | 2,304 | 809 | 751 | 72,429 | 3:00 PM | 362 | 610 | 6.7 | 0.59 | 5:34 PM | 80 | 0.13 |
| Ralph Av (![C](/src/mta_od_data/bullets/C.svg)), Outbound | 4,092 | 5,889 | 766 | 3,326 | 0 | 0 | 12,740 | 5:00 PM | 425 | 612 | 6.7 | 0.69 | 5:15 PM | 66 | 0.11 |
| 20 Av (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 4,091 | 5,311 | 3,689 | 402 | 0 | 0 | 11,660 | 7:00 AM | 602 | 612 | 6.7 | 0.98 | 8:23 AM | 66 | 0.11 |
| Saratoga Av (![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 4,089 | 5,666 | 3,466 | 623 | 100 | 100 | 13,679 | 7:00 AM | 613 | 487 | 8.4 | 1.26 | 8:00 AM | 96 | 0.20 |
| Hunters Point Av (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 4,080 | 7,227 | 3,017 | 1,063 | 0 | 0 | 71,338 | 4:00 PM | 537 | 547 | 7.5 | 0.98 | 4:03 PM | 31 | 0.06 |
| Bedford Park Blvd-Lehman College (![4](/src/mta_od_data/bullets/4.svg)), NB | 4,073 | 5,395 | 92 | 3,982 | 0 | 0 | 10,386 | 4:00 PM | 414 | 575 | 7.1 | 0.72 | 7:54 AM | 75 | 0.13 |
| 170 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), NB | 4,063 | 7,013 | 524 | 3,539 | 0 | 0 | 23,600 | 5:00 PM | 400 | 1,370 | 3.0 | 0.29 | 6:03 PM | 70 | 0.05 |
| 71 St (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 4,063 | 5,929 | 3,460 | 603 | 0 | 0 | 22,715 | 7:00 AM | 643 | 678 | 6.0 | 0.95 | 8:45 AM | 73 | 0.11 |
| Rockaway Av (![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 4,051 | 5,565 | 3,033 | 1,018 | 351 | 351 | 11,269 | 7:00 AM | 586 | 447 | 9.1 | 1.31 | 7:58 AM | 73 | 0.16 |
| 71 St (![D](/src/mta_od_data/bullets/D.svg)), SB | 4,032 | 5,884 | 624 | 3,408 | 0 | 0 | 22,059 | 5:00 PM | 530 | 722 | 5.6 | 0.73 | 6:41 PM | 81 | 0.11 |
| Brook Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 4,021 | 6,293 | 3,354 | 666 | 0 | 0 | 32,459 | 7:00 AM | 481 | 452 | 8.9 | 1.06 | 7:45 AM | 68 | 0.15 |
| 176 St (![4](/src/mta_od_data/bullets/4.svg)), NB | 4,009 | 5,441 | 545 | 3,464 | 0 | 0 | 33,217 | 5:00 PM | 430 | 580 | 6.9 | 0.74 | 6:08 PM | 59 | 0.10 |
| Wilson Av (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 3,990 | 4,723 | 2,912 | 1,078 | 0 | 0 | 28,557 | 8:00 AM | 452 | 754 | 5.3 | 0.60 | 8:50 AM | 31 | 0.04 |
| Lorimer St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)), Outbound | 3,988 | 6,128 | 1,514 | 2,474 | 113 | 113 | 27,991 | 5:00 PM | 459 | 489 | 8.1 | 0.94 | 6:17 PM | 52 | 0.11 |
| 20 Av (![D](/src/mta_od_data/bullets/D.svg)), SB | 3,983 | 5,172 | 378 | 3,604 | 0 | 0 | 11,338 | 5:00 PM | 571 | 686 | 5.8 | 0.83 | 5:22 PM | 82 | 0.12 |
| Woodhaven Blvd (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Jamaica | 3,975 | 4,767 | 1,814 | 2,161 | 48 | 45 | 16,990 | 5:00 PM | 390 | 433 | 9.2 | 0.90 | 6:26 PM | 40 | 0.09 |
| Howard Beach-JFK Airport (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 3,958 | 3,728 | 3,643 | 315 | 362 | 362 | 9,480 | 4:00 PM | 291 | 754 | 5.2 | 0.39 | 5:50 PM | 79 | 0.10 |
| Eastern Pkwy-Brooklyn Museum (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 3,945 | 4,496 | 3,144 | 801 | 174 | 174 | 30,898 | 8:00 AM | 537 | 566 | 7.0 | 0.95 | 8:35 AM | 41 | 0.07 |
| 183 St (![4](/src/mta_od_data/bullets/4.svg)), NB | 3,942 | 5,747 | 351 | 3,591 | 0 | 0 | 25,678 | 4:00 PM | 451 | 566 | 7.0 | 0.80 | 6:11 PM | 61 | 0.11 |
| Smith-9 Sts (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), NB | 3,941 | 5,139 | 3,067 | 874 | 49 | 49 | 44,358 | 4:00 PM | 380 | 956 | 4.1 | 0.40 | 4:08 PM | 25 | 0.03 |
| Smith-9 Sts (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), SB | 3,937 | 5,141 | 870 | 3,067 | 49 | 49 | 41,859 | 5:00 PM | 335 | 991 | 4.0 | 0.34 | 6:13 AM | 41 | 0.04 |
| Cleveland St (![J](/src/mta_od_data/bullets/J.svg)) | 3,892 | 6,678 | 1,962 | 1,930 | 27 | 13 | 43,037 | 7:00 AM | 387 | 759 | 5.1 | 0.51 | 7:42 AM | 44 | 0.06 |
| Eastern Pkwy-Brooklyn Museum (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Outbound | 3,889 | 4,432 | 714 | 3,175 | 183 | 179 | 33,531 | 6:00 PM | 479 | 564 | 6.9 | 0.85 | 6:03 PM | 58 | 0.10 |
| 62 St (![D](/src/mta_od_data/bullets/D.svg)), SB | 3,886 | 4,657 | 2,252 | 1,634 | 2,311 | 2,311 | 23,260 | 5:00 PM | 412 | 852 | 4.6 | 0.48 | 5:58 PM | 48 | 0.06 |
| 103 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 3,860 | 5,069 | 3,044 | 816 | 0 | 0 | 24,422 | 8:00 AM | 527 | 645 | 6.0 | 0.82 | 8:45 AM | 48 | 0.08 |
| Marble Hill-225 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 3,859 | 5,480 | 3,707 | 152 | 0 | 0 | 15,101 | 7:00 AM | 507 | 444 | 8.7 | 1.14 | 8:54 AM | 51 | 0.12 |
| Knickerbocker Av (![M](/src/mta_od_data/bullets/M.svg)), Inbound | 3,857 | 5,117 | 2,592 | 1,265 | 0 | 0 | 11,864 | 8:00 AM | 465 | 475 | 8.1 | 0.98 | 8:11 AM | 53 | 0.11 |
| Hunters Point Av (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 3,855 | 6,849 | 937 | 2,919 | 0 | 0 | 79,864 | 8:00 AM | 494 | 510 | 7.6 | 0.97 | 5:58 AM | 32 | 0.06 |
| 238 St (![1](/src/mta_od_data/bullets/1.svg)), Van Cortlandt | 3,840 | 4,569 | 54 | 3,786 | 92 | 46 | 4,382 | 5:00 PM | 563 | 616 | 6.2 | 0.91 | 5:26 PM | 88 | 0.14 |
| Rockaway Av (![C](/src/mta_od_data/bullets/C.svg)), Outbound | 3,839 | 5,295 | 907 | 2,932 | 0 | 0 | 10,573 | 5:00 PM | 400 | 934 | 4.1 | 0.43 | 4:56 PM | 64 | 0.07 |
| Marble Hill-225 St (![1](/src/mta_od_data/bullets/1.svg)), The Bronx | 3,830 | 5,438 | 139 | 3,690 | 0 | 0 | 14,805 | 5:00 PM | 457 | 455 | 8.4 | 1.00 | 4:17 PM | 43 | 0.10 |
| Botanic Garden (![S](/src/mta_od_data/bullets/S.svg)), Prospect Park | 3,817 | 5,110 | 1,404 | 2,413 | 2,654 | 2,654 | 2,765 | 8:00 AM | 357 | 285 | 13.4 | 1.25 | 8:35 AM | 50 | 0.18 |
| Brook Av (![6](/src/mta_od_data/bullets/6.svg)), NB | 3,792 | 5,936 | 674 | 3,119 | 0 | 0 | 28,600 | 5:00 PM | 372 | 379 | 10.0 | 0.98 | 6:16 PM | 53 | 0.14 |
| 103 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 3,784 | 4,963 | 801 | 2,983 | 0 | 0 | 24,615 | 5:00 PM | 387 | 645 | 5.9 | 0.60 | 5:44 PM | 41 | 0.06 |
| Lorimer St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)), Manhattan | 3,782 | 5,780 | 2,335 | 1,447 | 113 | 113 | 31,290 | 8:00 AM | 499 | 489 | 7.7 | 1.02 | 8:18 AM | 44 | 0.09 |
| Beverly Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 3,779 | 4,549 | 3,620 | 158 | 0 | 0 | 20,461 | 7:00 AM | 578 | 518 | 7.3 | 1.12 | 7:25 AM | 51 | 0.10 |
| Broadway (![G](/src/mta_od_data/bullets/G.svg)), Queens | 3,776 | 4,542 | 2,575 | 1,200 | 0 | 0 | 28,556 | 8:00 AM | 363 | 679 | 5.6 | 0.53 | 8:31 AM | 35 | 0.05 |
| Wilson Av (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 3,756 | 4,431 | 938 | 2,818 | 0 | 0 | 26,210 | 5:00 PM | 374 | 754 | 5.0 | 0.50 | 4:53 PM | 27 | 0.04 |
| 238 St (![1](/src/mta_od_data/bullets/1.svg)), Manhattan | 3,752 | 4,424 | 3,745 | 6 | 0 | 0 | 4,657 | 7:00 AM | 557 | 546 | 6.9 | 1.02 | 8:51 AM | 54 | 0.10 |
| Saratoga Av (![3](/src/mta_od_data/bullets/3.svg)), New Lots | 3,749 | 5,216 | 551 | 3,198 | 100 | 100 | 12,435 | 6:00 PM | 415 | 460 | 8.1 | 0.90 | 5:10 PM | 84 | 0.18 |
| Neck Rd (![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 3,707 | 4,651 | 3,122 | 585 | 0 | 0 | 10,742 | 7:00 AM | 606 | 435 | 8.5 | 1.39 | 8:49 AM | 71 | 0.16 |
| Westchester Sq-E Tremont Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 3,698 | 6,544 | 3,487 | 211 | 0 | 0 | 8,653 | 7:00 AM | 387 | 567 | 6.5 | 0.68 | 8:50 AM | 43 | 0.08 |
| 20 Av (![N](/src/mta_od_data/bullets/N.svg)), Manhattan | 3,692 | 3,871 | 3,271 | 421 | 0 | 0 | 16,318 | 7:00 AM | 536 | 651 | 5.7 | 0.82 | 8:21 AM | 62 | 0.09 |
| Bowery (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Downtown, platform unknown | 3,685 | 4,779 | 1,544 | 2,141 | 0 | 0 | 24,005 | 8:00 AM | 289 | | | | 9:08 AM | 30 | |
| Fort Hamilton Pkwy (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 3,653 | 4,248 | 2,701 | 952 | 0 | 0 | 26,250 | 8:00 AM | 420 | 595 | 6.1 | 0.71 | 7:08 AM | 39 | 0.07 |
| Fort Hamilton Pkwy (![D](/src/mta_od_data/bullets/D.svg)), SB | 3,606 | 4,193 | 951 | 2,655 | 0 | 0 | 25,124 | 5:00 PM | 343 | 644 | 5.6 | 0.53 | 5:12 PM | 41 | 0.06 |
| 39 Av-Dutch Kills (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Astoria | 3,602 | 2,904 | 398 | 3,205 | 0 | 0 | 44,935 | 6:00 PM | 354 | 586 | 6.1 | 0.60 | 5:31 PM | 35 | 0.06 |
| Mt Eden Av (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 3,588 | 5,282 | 3,082 | 506 | 0 | 0 | 38,879 | 7:00 AM | 479 | 602 | 6.0 | 0.79 | 6:06 AM | 33 | 0.05 |
| Bergen St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Outbound | 3,561 | 3,877 | 681 | 2,880 | 8 | 8 | 39,377 | 6:00 PM | 484 | 417 | 8.5 | 1.16 | 5:59 PM | 54 | 0.13 |
| E 149 St (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 3,560 | 4,923 | 3,010 | 551 | 0 | 0 | 27,486 | 7:00 AM | 517 | 467 | 7.6 | 1.11 | 7:41 AM | 71 | 0.15 |
| Bergen St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 3,553 | 3,883 | 2,914 | 640 | 8 | 8 | 36,618 | 8:00 AM | 627 | 418 | 8.5 | 1.50 | 8:14 AM | 51 | 0.12 |
| 163 St-Amsterdam Av (![C](/src/mta_od_data/bullets/C.svg)), Downtown | 3,550 | 5,035 | 2,907 | 643 | 0 | 0 | 6,935 | 7:00 AM | 386 | 730 | 4.9 | 0.53 | 7:36 AM | 55 | 0.08 |
| 36 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 3,541 | 5,502 | 2,363 | 1,178 | 201 | 201 | 40,393 | 8:00 AM | 438 | 789 | 4.5 | 0.56 | 8:52 AM | 28 | 0.04 |
| Beverly Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Flatbush | 3,539 | 4,263 | 161 | 3,378 | 0 | 0 | 19,267 | 6:00 PM | 453 | 518 | 6.8 | 0.87 | 6:09 PM | 50 | 0.10 |
| Westchester Sq-E Tremont Av (![6](/src/mta_od_data/bullets/6.svg)), Pelham Bay | 3,517 | 6,221 | 202 | 3,315 | 0 | 0 | 8,013 | 8:00 AM | 332 | 572 | 6.1 | 0.58 | 8:15 AM | 58 | 0.10 |
| Kingston Av (![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 3,510 | 4,906 | 3,068 | 441 | 0 | 0 | 16,548 | 8:00 AM | 407 | 557 | 6.3 | 0.73 | 8:07 AM | 64 | 0.12 |
| Sutphin Blvd (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 3,509 | 4,528 | 3,210 | 299 | 0 | 0 | 24,372 | 7:00 AM | 442 | 690 | 5.1 | 0.64 | 5:20 AM | 45 | 0.07 |
| 20 Av (![N](/src/mta_od_data/bullets/N.svg)), Coney Island | 3,505 | 3,681 | 408 | 3,097 | 0 | 0 | 16,276 | 5:00 PM | 432 | 548 | 6.4 | 0.79 | 4:43 PM | 66 | 0.12 |
| Neck Rd (![Q](/src/mta_od_data/bullets/Q.svg)), SB | 3,495 | 4,389 | 588 | 2,907 | 0 | 0 | 15,757 | 5:00 PM | 475 | 423 | 8.3 | 1.12 | 5:26 PM | 74 | 0.17 |
| 182-183 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 3,474 | 5,194 | 3,156 | 318 | 0 | 0 | 14,478 | 7:00 AM | 424 | 1,702 | 2.0 | 0.25 | 7:28 AM | 63 | 0.04 |
| 190 St (![A](/src/mta_od_data/bullets/A.svg)), Downtown | 3,473 | 5,158 | 3,302 | 171 | 0 | 0 | 12,035 | 8:00 AM | 553 | 900 | 3.9 | 0.62 | 7:48 AM | 59 | 0.07 |
| 80 St (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 3,473 | 4,756 | 3,088 | 385 | 70 | 70 | 28,001 | 7:00 AM | 510 | 688 | 5.1 | 0.74 | 6:21 AM | 45 | 0.07 |
| St Lawrence Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 3,469 | 4,592 | 2,937 | 532 | 0 | 0 | 12,999 | 7:00 AM | 482 | 575 | 6.0 | 0.84 | 8:56 AM | 59 | 0.10 |
| 39 Av-Dutch Kills (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Manhattan | 3,468 | 2,796 | 3,136 | 332 | 0 | 0 | 45,828 | 8:00 AM | 464 | 638 | 5.4 | 0.73 | 8:57 AM | 41 | 0.06 |
| Central Av (![M](/src/mta_od_data/bullets/M.svg)), Inbound | 3,455 | 4,910 | 2,624 | 831 | 0 | 0 | 13,625 | 8:00 AM | 504 | 521 | 6.6 | 0.97 | 8:13 AM | 68 | 0.13 |
| 174-175 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 3,436 | 5,348 | 2,952 | 485 | 0 | 0 | 20,619 | 8:00 AM | 319 | 1,330 | 2.6 | 0.24 | 7:31 AM | 50 | 0.04 |
| Botanic Garden (![S](/src/mta_od_data/bullets/S.svg)), Franklin Av | 3,436 | 4,546 | 2,270 | 1,166 | 2,407 | 2,407 | 2,300 | 8:00 AM | 294 | 277 | 12.4 | 1.06 | 4:13 PM | 36 | 0.13 |
| Alabama Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 3,428 | 4,622 | 1,749 | 1,680 | 38 | 19 | 50,656 | 7:00 AM | 321 | 854 | 4.0 | 0.38 | 7:53 AM | 27 | 0.03 |
| E 149 St (![6](/src/mta_od_data/bullets/6.svg)), NB | 3,422 | 4,748 | 585 | 2,837 | 0 | 0 | 23,948 | 4:00 PM | 391 | 504 | 6.8 | 0.77 | 6:20 PM | 48 | 0.09 |
| 190 St (![A](/src/mta_od_data/bullets/A.svg)), Uptown | 3,406 | 5,051 | 136 | 3,270 | 0 | 0 | 11,501 | 6:00 PM | 397 | 900 | 3.8 | 0.44 | 6:03 PM | 51 | 0.06 |
| 25 St (![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 3,391 | 4,251 | 2,567 | 823 | 39 | 39 | 37,191 | 8:00 AM | 419 | 673 | 5.0 | 0.62 | 8:43 AM | 39 | 0.06 |
| 80 St (![A](/src/mta_od_data/bullets/A.svg)), Outbound | 3,388 | 4,643 | 341 | 3,047 | 70 | 70 | 25,451 | 5:00 PM | 411 | 643 | 5.3 | 0.64 | 7:01 PM | 53 | 0.08 |
| 25 Av (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 3,358 | 5,199 | 3,018 | 339 | 0 | 0 | 4,371 | 7:00 AM | 569 | 699 | 4.8 | 0.81 | 8:37 AM | 63 | 0.09 |
| Rockaway Av (![3](/src/mta_od_data/bullets/3.svg)), New Lots | 3,355 | 4,600 | 852 | 2,503 | 351 | 351 | 10,483 | 4:00 PM | 326 | 427 | 7.9 | 0.76 | 5:11 PM | 60 | 0.14 |
| 21 St (![G](/src/mta_od_data/bullets/G.svg)) | 3,354 | 3,641 | 1,634 | 1,719 | 0 | 0 | 57,339 | 5:00 PM | 334 | 1,177 | 2.8 | 0.28 | 8:41 AM | 32 | 0.03 |
| Sutphin Blvd (![F](/src/mta_od_data/bullets/F.svg)), Jamaica | 3,350 | 4,332 | 316 | 3,034 | 0 | 0 | 23,535 | 5:00 PM | 375 | 695 | 4.8 | 0.54 | 5:10 PM | 41 | 0.06 |
| Mt Eden Av (![4](/src/mta_od_data/bullets/4.svg)), NB | 3,333 | 4,916 | 514 | 2,819 | 0 | 0 | 36,166 | 5:00 PM | 347 | 567 | 5.9 | 0.61 | 6:07 PM | 48 | 0.08 |
| Bowery (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 3,330 | 4,317 | 1,796 | 1,534 | 0 | 0 | 20,770 | 5:00 PM | 393 | 672 | 5.0 | 0.59 | 6:41 PM | 26 | 0.04 |
| 65 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 3,325 | 4,122 | 1,959 | 1,367 | 7 | 7 | 30,848 | 7:00 AM | 364 | 687 | 4.8 | 0.53 | 7:09 AM | 28 | 0.04 |
| Freeman St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 3,316 | 4,525 | 2,831 | 485 | 0 | 0 | 35,795 | 7:00 AM | 443 | 474 | 7.0 | 0.94 | 7:52 AM | 46 | 0.10 |
| Avenue U (![N](/src/mta_od_data/bullets/N.svg)), Manhattan | 3,306 | 3,470 | 3,010 | 296 | 0 | 0 | 5,635 | 7:00 AM | 530 | 818 | 4.0 | 0.65 | 8:46 AM | 62 | 0.08 |
| Freeman St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 3,260 | 4,454 | 505 | 2,756 | 0 | 0 | 33,295 | 5:00 PM | 364 | 437 | 7.5 | 0.83 | 5:13 PM | 49 | 0.11 |
| 25 Av (![D](/src/mta_od_data/bullets/D.svg)), Coney Island | 3,217 | 4,980 | 309 | 2,908 | 0 | 0 | 4,285 | 6:00 PM | 420 | 663 | 4.9 | 0.63 | 6:49 PM | 65 | 0.10 |
| Knickerbocker Av (![M](/src/mta_od_data/bullets/M.svg)), Middle Village | 3,206 | 4,279 | 1,118 | 2,088 | 0 | 0 | 11,556 | 4:00 PM | 343 | 452 | 7.1 | 0.76 | 5:46 PM | 50 | 0.11 |
| Avenue U (![N](/src/mta_od_data/bullets/N.svg)), Coney Island | 3,172 | 3,327 | 238 | 2,934 | 0 | 0 | 5,872 | 6:00 PM | 395 | 850 | 3.7 | 0.46 | 5:35 PM | 60 | 0.07 |
| Gun Hill Rd (![5](/src/mta_od_data/bullets/5.svg)), Eastchester | 3,167 | 4,500 | 60 | 3,108 | 0 | 0 | 4,990 | 5:00 PM | 414 | 748 | 4.2 | 0.55 | 5:59 PM | 99 | 0.13 |
| Gun Hill Rd (![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 3,167 | 4,498 | 3,107 | 60 | 0 | 0 | 5,275 | 7:00 AM | 495 | 594 | 5.3 | 0.83 | 7:41 AM | 88 | 0.15 |
| Kingston Av (![3](/src/mta_od_data/bullets/3.svg)), Outbound | 3,164 | 4,442 | 426 | 2,738 | 0 | 0 | 19,390 | 5:00 PM | 369 | 557 | 5.7 | 0.66 | 6:24 PM | 52 | 0.09 |
| Ditmas Av (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 3,146 | 4,208 | 2,520 | 626 | 0 | 0 | 14,589 | 8:00 AM | 440 | 770 | 4.1 | 0.57 | 7:45 AM | 61 | 0.08 |
| Pennsylvania Av (![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 3,144 | 5,008 | 3,098 | 46 | 245 | 245 | 6,196 | 7:00 AM | 385 | 485 | 6.5 | 0.79 | 7:55 AM | 68 | 0.14 |
| Allerton Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 3,119 | 5,440 | 2,842 | 277 | 0 | 0 | 16,715 | 7:00 AM | 483 | 588 | 5.3 | 0.82 | 8:45 AM | 46 | 0.08 |
| 25 St (![R](/src/mta_od_data/bullets/R.svg)), SB | 3,105 | 3,884 | 687 | 2,418 | 39 | 39 | 34,071 | 5:00 PM | 347 | 672 | 4.6 | 0.52 | 5:03 PM | 40 | 0.06 |
| Beverley Rd (![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 3,077 | 3,274 | 2,648 | 429 | 0 | 0 | 25,977 | 8:00 AM | 447 | 576 | 5.3 | 0.78 | 8:30 AM | 49 | 0.09 |
| Pennsylvania Av (![3](/src/mta_od_data/bullets/3.svg)), New Lots | 3,067 | 4,885 | 47 | 3,020 | 245 | 245 | 5,735 | 5:00 PM | 337 | 520 | 5.9 | 0.65 | 5:14 PM | 77 | 0.15 |
| 182-183 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), NB | 3,062 | 4,592 | 223 | 2,839 | 0 | 0 | 15,161 | 3:00 PM | 300 | 1,722 | 1.8 | 0.17 | 4:37 PM | 44 | 0.03 |
| 174-175 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), NB | 3,059 | 4,772 | 410 | 2,649 | 0 | 0 | 21,476 | 8:00 AM | 258 | 1,300 | 2.4 | 0.20 | 5:03 PM | 49 | 0.04 |
| 163 St-Amsterdam Av (![C](/src/mta_od_data/bullets/C.svg)), Uptown | 3,023 | 4,291 | 386 | 2,637 | 0 | 0 | 5,644 | 5:00 PM | 321 | 719 | 4.2 | 0.45 | 5:59 PM | 50 | 0.07 |
| Allerton Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 3,022 | 5,272 | 265 | 2,757 | 0 | 0 | 15,347 | 6:00 PM | 346 | 587 | 5.1 | 0.59 | 5:26 PM | 60 | 0.10 |
| New Lots Av (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 3,013 | 4,666 | 2,831 | 182 | 268 | 268 | 13,675 | 7:00 AM | 381 | 350 | 8.6 | 1.09 | 7:57 AM | 29 | 0.08 |
| Broad Channel (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)), Inbound | 2,993 | 5,825 | 1,475 | 1,518 | 2,765 | 1,496 | 8,320 | 7:00 AM | 249 | 791 | 3.8 | 0.31 | 6:30 AM | 111 | 0.14 |
| Central Av (![M](/src/mta_od_data/bullets/M.svg)), Middle Village | 2,991 | 4,272 | 732 | 2,258 | 0 | 0 | 12,912 | 6:00 PM | 362 | 502 | 6.0 | 0.72 | 5:44 PM | 56 | 0.11 |
| Beverley Rd (![Q](/src/mta_od_data/bullets/Q.svg)), SB | 2,974 | 3,167 | 438 | 2,536 | 0 | 0 | 29,240 | 6:00 PM | 372 | 590 | 5.0 | 0.63 | 6:02 PM | 48 | 0.08 |
| St Lawrence Av (![6](/src/mta_od_data/bullets/6.svg)), NB | 2,963 | 3,925 | 363 | 2,600 | 0 | 0 | 10,538 | 5:00 PM | 312 | 542 | 5.5 | 0.58 | 4:03 PM | 32 | 0.06 |
| President St-Medgar Evers College (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 2,955 | 3,859 | 2,521 | 433 | 0 | 0 | 40,361 | 8:00 AM | 435 | 515 | 5.7 | 0.84 | 8:09 AM | 40 | 0.08 |
| 65 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 2,954 | 3,678 | 1,215 | 1,738 | 7 | 7 | 37,574 | 4:00 PM | 279 | 682 | 4.3 | 0.41 | 5:41 PM | 24 | 0.03 |
| Ditmas Av (![F](/src/mta_od_data/bullets/F.svg)), SB | 2,933 | 3,917 | 602 | 2,331 | 0 | 0 | 12,626 | 5:00 PM | 302 | 648 | 4.5 | 0.47 | 5:00 PM | 35 | 0.05 |
| President St-Medgar Evers College (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Flatbush | 2,923 | 3,816 | 450 | 2,473 | 2 | 1 | 38,103 | 6:00 PM | 345 | 517 | 5.7 | 0.67 | 6:01 PM | 36 | 0.07 |
| New Lots Av (![L](/src/mta_od_data/bullets/L.svg)), Canarsie | 2,901 | 4,497 | 187 | 2,714 | 268 | 268 | 12,368 | 5:00 PM | 332 | 355 | 8.2 | 0.94 | 4:16 PM | 31 | 0.09 |
| 85 St-Forest Pkwy (![J](/src/mta_od_data/bullets/J.svg)), Manhattan | 2,893 | 5,344 | 1,653 | 1,239 | 17 | 17 | 17,132 | 7:00 AM | 340 | 424 | 6.8 | 0.80 | 7:35 AM | 48 | 0.11 |
| Buhre Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 2,883 | 4,101 | 2,807 | 76 | 0 | 0 | 4,580 | 7:00 AM | 569 | 592 | 4.9 | 0.96 | 8:47 AM | 61 | 0.10 |
| Broad Channel (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)), Rockaways | 2,872 | 5,665 | 1,458 | 1,413 | 2,649 | 1,438 | 7,414 | 4:00 PM | 256 | 799 | 3.6 | 0.32 | 5:00 PM | 86 | 0.11 |
| 75 St-Elderts Ln (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Manhattan | 2,866 | 3,403 | 1,860 | 1,006 | 12 | 12 | 17,482 | 7:00 AM | 314 | 392 | 7.3 | 0.80 | 7:43 AM | 49 | 0.12 |
| 18 Av (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 2,861 | 3,925 | 2,221 | 641 | 0 | 0 | 12,995 | 7:00 AM | 384 | 958 | 3.0 | 0.40 | 7:43 AM | 47 | 0.05 |
| 75 St-Elderts Ln (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Jamaica | 2,843 | 3,385 | 1,010 | 1,833 | 12 | 12 | 17,425 | 7:00 AM | 280 | 465 | 6.1 | 0.60 | 6:23 PM | 41 | 0.09 |
| 50 St (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 2,816 | 3,411 | 1,790 | 1,026 | 0 | 0 | 25,412 | 8:00 AM | 343 | 694 | 4.1 | 0.49 | 8:34 AM | 28 | 0.04 |
| Park Pl (![S](/src/mta_od_data/bullets/S.svg)) | 2,795 | 3,426 | 1,438 | 1,357 | 0 | 0 | 7,830 | 8:00 AM | 277 | 216 | 12.9 | 1.28 | 8:12 AM | 27 | 0.12 |
| 75 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 2,771 | 3,854 | 2,372 | 399 | 28 | 28 | 47,789 | 8:00 AM | 442 | 701 | 4.0 | 0.63 | 8:59 AM | 34 | 0.05 |
| Chauncey St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Manhattan | 2,749 | 3,973 | 1,519 | 1,230 | 13 | 13 | 15,663 | 8:00 AM | 268 | 492 | 5.6 | 0.55 | 8:47 AM | 38 | 0.08 |
| 233 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 2,748 | 4,909 | 2,696 | 52 | 0 | 0 | 5,181 | 7:00 AM | 333 | 618 | 4.4 | 0.54 | 8:37 AM | 36 | 0.06 |
| 18 Av (![F](/src/mta_od_data/bullets/F.svg)), SB | 2,733 | 3,747 | 598 | 2,135 | 0 | 0 | 11,094 | 5:00 PM | 301 | 933 | 2.9 | 0.32 | 5:08 PM | 32 | 0.03 |
| 85 St-Forest Pkwy (![J](/src/mta_od_data/bullets/J.svg)), Jamaica | 2,733 | 5,064 | 1,183 | 1,549 | 17 | 17 | 16,739 | 5:00 PM | 260 | 421 | 6.5 | 0.62 | 5:40 PM | 49 | 0.12 |
| 75 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Jamaica | 2,732 | 3,813 | 365 | 2,367 | 28 | 28 | 46,709 | 5:00 PM | 353 | 695 | 3.9 | 0.51 | 5:04 PM | 31 | 0.04 |
| 50 St (![D](/src/mta_od_data/bullets/D.svg)), SB | 2,725 | 3,305 | 1,021 | 1,703 | 0 | 0 | 24,371 | 5:00 PM | 273 | 658 | 4.1 | 0.41 | 8:16 AM | 30 | 0.05 |
| Flushing Av (![G](/src/mta_od_data/bullets/G.svg)), SB | 2,722 | 2,600 | 1,168 | 1,554 | 0 | 0 | 26,907 | 8:00 AM | 265 | 770 | 3.5 | 0.34 | 9:19 AM | 31 | 0.04 |
| Avenue H (![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 2,720 | 3,549 | 2,035 | 685 | 0 | 0 | 19,039 | 8:00 AM | 392 | 309 | 8.8 | 1.27 | 8:58 AM | 39 | 0.13 |
| Nostrand Av (![3](/src/mta_od_data/bullets/3.svg)), Outbound | 2,720 | 4,331 | 749 | 1,970 | 0 | 0 | 21,379 | 5:00 PM | 343 | 562 | 4.8 | 0.61 | 6:22 PM | 42 | 0.08 |
| Buhre Av (![6](/src/mta_od_data/bullets/6.svg)), Pelham Bay | 2,710 | 3,851 | 60 | 2,650 | 0 | 0 | 4,190 | 5:00 PM | 373 | 567 | 4.8 | 0.66 | 4:51 PM | 51 | 0.09 |
| Howard Beach-JFK Airport (![A](/src/mta_od_data/bullets/A.svg)), Rockaways | 2,696 | 2,853 | 327 | 2,368 | 362 | 362 | 8,500 | 5:00 PM | 249 | 860 | 3.1 | 0.29 | 4:53 PM | 59 | 0.07 |
| Avenue H (![Q](/src/mta_od_data/bullets/Q.svg)), SB | 2,680 | 3,500 | 695 | 1,985 | 0 | 0 | 24,093 | 5:00 PM | 267 | 414 | 6.5 | 0.64 | 6:06 PM | 35 | 0.09 |
| 233 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 2,645 | 4,728 | 47 | 2,598 | 0 | 0 | 4,758 | 4:00 PM | 288 | 592 | 4.5 | 0.49 | 4:56 PM | 48 | 0.08 |
| Nostrand Av (![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 2,637 | 4,180 | 1,994 | 643 | 0 | 0 | 18,974 | 8:00 AM | 354 | 561 | 4.7 | 0.63 | 8:10 AM | 50 | 0.09 |
| Flushing Av (![G](/src/mta_od_data/bullets/G.svg)), Queens | 2,616 | 2,489 | 1,531 | 1,085 | 0 | 0 | 28,226 | 5:00 PM | 248 | 798 | 3.3 | 0.31 | 5:52 PM | 24 | 0.03 |
| Intervale Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 2,549 | 3,423 | 2,095 | 453 | 0 | 0 | 41,598 | 7:00 AM | 294 | 474 | 5.4 | 0.62 | 7:56 AM | 29 | 0.06 |
| Van Siclen Av (![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 2,528 | 3,287 | 2,268 | 260 | 2 | 2 | 5,830 | 7:00 AM | 405 | 619 | 4.1 | 0.65 | 7:12 AM | 52 | 0.08 |
| Neptune Av (![F](/src/mta_od_data/bullets/F.svg)) | 2,479 | 3,098 | 1,235 | 1,244 | 0 | 0 | 7,705 | 7:00 AM | 272 | 877 | 2.8 | 0.31 | 7:44 AM | 28 | 0.03 |
| W 8 St-NY Aquarium (![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Coney Island Q | 2,477 | 3,100 | 55 | 2,422 | 886 | 886 | 8,382 | 6:00 PM | 264 | 676 | 3.7 | 0.39 | 6:48 PM | 61 | 0.09 |
| Sutter Av (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 2,465 | 3,850 | 1,901 | 564 | 296 | 296 | 19,711 | 7:00 AM | 273 | 339 | 7.3 | 0.81 | 8:57 AM | 20 | 0.06 |
| Pelham Pkwy (![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 2,429 | 3,459 | 2,276 | 152 | 0 | 0 | 8,230 | 7:00 AM | 438 | 718 | 3.4 | 0.61 | 7:43 AM | 70 | 0.10 |
| 145 St (![3](/src/mta_od_data/bullets/3.svg)), Downtown | 2,421 | 3,409 | 2,421 | 0 | 0 | 0 | 2,349 | 7:00 AM | 340 | 351 | 6.9 | 0.97 | 7:11 AM | 47 | 0.13 |
| Longwood Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 2,407 | 3,307 | 1,882 | 525 | 0 | 0 | 26,156 | 7:00 AM | 290 | 552 | 4.4 | 0.53 | 7:39 AM | 35 | 0.06 |
| 88 St (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 2,401 | 3,310 | 2,199 | 202 | 92 | 92 | 26,188 | 7:00 AM | 436 | 768 | 3.1 | 0.57 | 6:19 AM | 37 | 0.05 |
| Intervale Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 2,398 | 3,226 | 467 | 1,931 | 0 | 0 | 38,821 | 4:00 PM | 237 | 468 | 5.1 | 0.51 | 5:10 PM | 32 | 0.07 |
| Ocean Pkwy (![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 2,381 | 3,321 | 1,996 | 385 | 0 | 0 | 9,961 | 8:00 AM | 268 | 886 | 2.7 | 0.30 | 8:42 AM | 32 | 0.04 |
| Bay 50 St (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 2,356 | 2,861 | 1,913 | 442 | 0 | 0 | 2,798 | 7:00 AM | 323 | 712 | 3.3 | 0.45 | 7:36 AM | 45 | 0.06 |
| Ocean Pkwy (![Q](/src/mta_od_data/bullets/Q.svg)), Coney Island | 2,345 | 3,267 | 402 | 1,943 | 0 | 0 | 10,402 | 6:00 PM | 237 | 953 | 2.5 | 0.25 | 5:33 PM | 39 | 0.04 |
| Pelham Pkwy (![5](/src/mta_od_data/bullets/5.svg)), Eastchester | 2,345 | 3,361 | 194 | 2,152 | 0 | 0 | 7,904 | 6:00 PM | 290 | 718 | 3.3 | 0.40 | 5:56 PM | 74 | 0.10 |
| 88 St (![A](/src/mta_od_data/bullets/A.svg)), Outbound | 2,334 | 3,218 | 186 | 2,148 | 92 | 92 | 23,644 | 5:00 PM | 318 | 672 | 3.5 | 0.47 | 7:03 PM | 40 | 0.06 |
| Bay 50 St (![D](/src/mta_od_data/bullets/D.svg)), Coney Island | 2,310 | 2,807 | 443 | 1,867 | 0 | 0 | 2,727 | 5:00 PM | 232 | 674 | 3.4 | 0.34 | 7:52 AM | 34 | 0.05 |
| Sutter Av (![L](/src/mta_od_data/bullets/L.svg)), Canarsie | 2,308 | 3,602 | 515 | 1,793 | 296 | 296 | 18,876 | 5:00 PM | 222 | 415 | 5.6 | 0.53 | 4:38 PM | 19 | 0.05 |
| Kings Hwy (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 2,304 | 3,591 | 1,887 | 417 | 0 | 0 | 7,567 | 7:00 AM | 326 | 917 | 2.5 | 0.36 | 7:36 AM | 41 | 0.05 |
| Cypress Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 2,303 | 3,716 | 1,946 | 357 | 0 | 0 | 31,179 | 7:00 AM | 258 | 372 | 6.2 | 0.69 | 7:44 AM | 38 | 0.10 |
| Hewes St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)), Manhattan | 2,298 | 3,589 | 1,628 | 670 | 26 | 26 | 32,955 | 8:00 AM | 284 | 523 | 4.4 | 0.54 | 8:20 AM | 36 | 0.07 |
| Van Siclen Av (![C](/src/mta_od_data/bullets/C.svg)), Outbound | 2,280 | 2,969 | 208 | 2,072 | 2 | 2 | 5,499 | 5:00 PM | 283 | 595 | 3.8 | 0.48 | 5:04 PM | 35 | 0.06 |
| 104 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Manhattan | 2,278 | 2,907 | 1,043 | 1,235 | 1 | 1 | 16,976 | 4:00 PM | 190 | 417 | 5.5 | 0.45 | 7:27 AM | 35 | 0.08 |
| 145 St (![3](/src/mta_od_data/bullets/3.svg)), Harlem | 2,278 | 3,209 | 0 | 2,278 | 0 | 0 | 2,159 | 5:00 PM | 254 | 355 | 6.4 | 0.72 | 6:05 PM | 34 | 0.10 |
| Longwood Av (![6](/src/mta_od_data/bullets/6.svg)), NB | 2,263 | 3,128 | 473 | 1,789 | 0 | 0 | 22,744 | 4:00 PM | 205 | 533 | 4.2 | 0.38 | 6:30 AM | 26 | 0.05 |
| 104 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Jamaica | 2,234 | 2,861 | 1,247 | 988 | 1 | 1 | 16,975 | 7:00 AM | 249 | 410 | 5.4 | 0.61 | 7:37 AM | 34 | 0.08 |
| Chauncey St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Outbound | 2,214 | 3,211 | 1,000 | 1,214 | 13 | 13 | 15,489 | 6:00 PM | 227 | 492 | 4.5 | 0.46 | 6:03 PM | 39 | 0.08 |
| Avenue N (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 2,206 | 3,218 | 1,883 | 323 | 0 | 0 | 10,612 | 8:00 AM | 353 | 709 | 3.1 | 0.50 | 7:39 AM | 49 | 0.07 |
| Nereid Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 2,197 | 3,739 | 2,142 | 55 | 110 | 55 | 3,091 | 6:00 AM | 366 | 589 | 3.7 | 0.62 | 6:23 AM | 58 | 0.10 |
| 225 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 2,174 | 3,977 | 2,098 | 76 | 0 | 0 | 7,801 | 7:00 AM | 331 | 626 | 3.5 | 0.53 | 8:39 AM | 35 | 0.06 |
| Morris Park (![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 2,170 | 2,723 | 2,097 | 73 | 0 | 0 | 10,433 | 7:00 AM | 421 | 579 | 3.7 | 0.73 | 7:44 AM | 70 | 0.12 |
| Shepherd Av (![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 2,164 | 3,513 | 1,838 | 326 | 1 | 1 | 4,252 | 7:00 AM | 272 | 431 | 5.0 | 0.63 | 7:42 AM | 39 | 0.09 |
| Hewes St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)), Outbound | 2,161 | 3,371 | 617 | 1,544 | 26 | 26 | 29,848 | 5:00 PM | 237 | 522 | 4.1 | 0.45 | 6:30 PM | 32 | 0.06 |
| Avenue P (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 2,151 | 2,781 | 1,816 | 335 | 0 | 0 | 9,119 | 8:00 AM | 358 | 617 | 3.5 | 0.58 | 7:38 AM | 58 | 0.09 |
| W 8 St-NY Aquarium (![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan Q | 2,147 | 2,677 | 2,085 | 61 | 667 | 667 | 8,261 | 5:00 PM | 221 | 716 | 3.0 | 0.31 | 4:48 PM | 47 | 0.07 |
| Kings Hwy (![F](/src/mta_od_data/bullets/F.svg)), SB | 2,138 | 3,342 | 358 | 1,780 | 0 | 0 | 5,924 | 6:00 PM | 235 | 959 | 2.2 | 0.24 | 6:01 PM | 33 | 0.03 |
| Avenue X (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 2,137 | 2,796 | 1,750 | 386 | 0 | 0 | 5,173 | 7:00 AM | 313 | 649 | 3.3 | 0.48 | 7:33 AM | 46 | 0.07 |
| Bushwick Av-Aberdeen St (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 2,135 | 2,294 | 1,593 | 543 | 1 | 1 | 28,042 | 8:00 AM | 215 | 590 | 3.6 | 0.36 | 8:49 AM | 17 | 0.03 |
| 155 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Downtown | 2,133 | 3,776 | 1,477 | 656 | 0 | 0 | 38,619 | 8:00 AM | 251 | 1,320 | 1.6 | 0.19 | 7:20 AM | 31 | 0.02 |
| Cypress Av (![6](/src/mta_od_data/bullets/6.svg)), NB | 2,128 | 3,431 | 330 | 1,798 | 0 | 0 | 27,476 | 7:00 AM | 186 | 367 | 5.8 | 0.51 | 6:17 PM | 25 | 0.07 |
| Baychester Av (![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 2,117 | 4,054 | 2,099 | 18 | 0 | 0 | 3,237 | 7:00 AM | 329 | 654 | 3.2 | 0.50 | 7:38 AM | 56 | 0.09 |
| 155 St (![C](/src/mta_od_data/bullets/C.svg)), Downtown | 2,097 | 3,073 | 1,818 | 279 | 0 | 0 | 9,563 | 8:00 AM | 252 | 713 | 2.9 | 0.35 | 7:37 AM | 32 | 0.05 |
| 111 St (![J](/src/mta_od_data/bullets/J.svg)), Manhattan | 2,078 | 1,305 | 987 | 1,092 | 7 | 7 | 17,379 | 7:00 AM | 193 | 388 | 5.4 | 0.50 | 5:44 PM | 28 | 0.07 |
| Liberty Av (![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 2,065 | 3,059 | 1,894 | 171 | 1 | 1 | 7,927 | 7:00 AM | 227 | 797 | 2.6 | 0.29 | 7:46 AM | 30 | 0.04 |
| 155 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), The Bronx | 2,064 | 3,669 | 672 | 1,393 | 0 | 0 | 36,609 | 4:00 PM | 180 | 1,305 | 1.6 | 0.14 | 6:06 PM | 23 | 0.02 |
| 219 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 2,054 | 3,541 | 1,960 | 95 | 0 | 0 | 9,804 | 7:00 AM | 353 | 600 | 3.4 | 0.59 | 8:40 AM | 32 | 0.05 |
| Avenue N (![F](/src/mta_od_data/bullets/F.svg)), SB | 2,051 | 2,997 | 289 | 1,762 | 0 | 0 | 8,823 | 5:00 PM | 253 | 682 | 3.0 | 0.37 | 6:13 PM | 32 | 0.05 |
| 121 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Manhattan | 2,043 | 2,552 | 1,117 | 926 | 36 | 36 | 17,293 | 8:00 AM | 192 | 397 | 5.1 | 0.48 | 7:25 AM | 30 | 0.08 |
| Baychester Av (![5](/src/mta_od_data/bullets/5.svg)), Eastchester | 2,040 | 3,907 | 20 | 2,020 | 5 | 2 | 3,030 | 6:00 PM | 269 | 609 | 3.3 | 0.44 | 6:01 PM | 61 | 0.10 |
| 225 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 2,034 | 3,721 | 69 | 1,965 | 0 | 0 | 7,287 | 4:00 PM | 236 | 516 | 3.9 | 0.46 | 4:54 PM | 40 | 0.08 |
| Avenue P (![F](/src/mta_od_data/bullets/F.svg)), SB | 2,027 | 2,627 | 309 | 1,718 | 0 | 0 | 7,394 | 5:00 PM | 265 | 634 | 3.2 | 0.42 | 6:15 PM | 33 | 0.05 |
| 86 St (![N](/src/mta_od_data/bullets/N.svg)), Manhattan | 2,015 | 2,386 | 1,778 | 237 | 2 | 1 | 4,153 | 7:00 AM | 265 | 542 | 3.7 | 0.49 | 8:45 AM | 34 | 0.06 |
| Morris Park (![5](/src/mta_od_data/bullets/5.svg)), Eastchester | 2,012 | 2,527 | 73 | 1,940 | 0 | 0 | 9,982 | 6:00 PM | 285 | 621 | 3.2 | 0.46 | 5:55 PM | 72 | 0.12 |
| Liberty Av (![C](/src/mta_od_data/bullets/C.svg)), Outbound | 2,007 | 2,980 | 180 | 1,827 | 1 | 1 | 7,391 | 5:00 PM | 210 | 740 | 2.7 | 0.28 | 3:41 PM | 27 | 0.04 |
| 86 St (![N](/src/mta_od_data/bullets/N.svg)), Coney Island | 2,000 | 2,358 | 258 | 1,741 | 115 | 57 | 4,368 | 5:00 PM | 205 | 626 | 3.2 | 0.33 | 5:36 PM | 32 | 0.05 |
| Van Siclen Av (![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 1,992 | 3,168 | 1,992 | 0 | 167 | 167 | 4,250 | 7:00 AM | 295 | 508 | 3.9 | 0.58 | 7:54 AM | 56 | 0.11 |
| 215 St (![1](/src/mta_od_data/bullets/1.svg)), The Bronx | 1,968 | 1,930 | 205 | 1,762 | 0 | 0 | 18,290 | 3:00 PM | 178 | 393 | 5.0 | 0.45 | 7:19 AM | 25 | 0.06 |
| Burke Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 1,961 | 3,517 | 1,830 | 131 | 0 | 0 | 15,162 | 7:00 AM | 290 | 593 | 3.3 | 0.49 | 8:43 AM | 30 | 0.05 |
| Nereid Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 1,952 | 3,351 | 4 | 1,947 | 8 | 4 | 2,858 | 5:00 PM | 236 | 603 | 3.2 | 0.39 | 5:35 PM | 41 | 0.07 |
| Avenue X (![F](/src/mta_od_data/bullets/F.svg)), Coney Island | 1,930 | 2,535 | 307 | 1,623 | 0 | 0 | 3,621 | 5:00 PM | 211 | 653 | 3.0 | 0.32 | 6:07 PM | 47 | 0.07 |
| 111 St (![J](/src/mta_od_data/bullets/J.svg)), Jamaica | 1,920 | 1,207 | 1,032 | 887 | 7 | 7 | 17,173 | 7:00 AM | 184 | 382 | 5.0 | 0.48 | 6:42 AM | 24 | 0.06 |
| Shepherd Av (![C](/src/mta_od_data/bullets/C.svg)), Outbound | 1,906 | 3,095 | 215 | 1,691 | 1 | 1 | 4,016 | 5:00 PM | 217 | 431 | 4.4 | 0.50 | 3:44 PM | 33 | 0.08 |
| 121 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Jamaica | 1,896 | 2,362 | 870 | 1,026 | 36 | 36 | 17,379 | 6:00 PM | 184 | 397 | 4.8 | 0.46 | 6:31 PM | 29 | 0.07 |
| Van Siclen Av (![3](/src/mta_od_data/bullets/3.svg)), New Lots | 1,894 | 3,010 | 0 | 1,894 | 167 | 167 | 3,888 | 5:00 PM | 237 | 542 | 3.5 | 0.44 | 5:15 PM | 46 | 0.09 |
| 155 St (![C](/src/mta_od_data/bullets/C.svg)), Uptown | 1,860 | 2,728 | 189 | 1,671 | 0 | 0 | 8,092 | 5:00 PM | 184 | 714 | 2.6 | 0.26 | 5:57 PM | 28 | 0.04 |
| 215 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 1,856 | 1,816 | 1,689 | 167 | 0 | 0 | 18,641 | 7:00 AM | 253 | 447 | 4.2 | 0.57 | 7:10 AM | 16 | 0.04 |
| 219 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 1,850 | 3,189 | 90 | 1,761 | 0 | 0 | 9,162 | 5:00 PM | 214 | 520 | 3.6 | 0.41 | 5:31 PM | 37 | 0.07 |
| Zerega Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 1,834 | 2,784 | 1,719 | 115 | 0 | 0 | 12,025 | 7:00 AM | 306 | 594 | 3.1 | 0.52 | 6:14 AM | 35 | 0.06 |
| Bronx Park East (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 1,831 | 2,734 | 1,586 | 246 | 0 | 0 | 22,710 | 7:00 AM | 313 | 634 | 2.9 | 0.49 | 8:49 AM | 28 | 0.04 |
| Burke Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 1,778 | 3,171 | 85 | 1,692 | 0 | 0 | 13,920 | 6:00 PM | 217 | 527 | 3.4 | 0.41 | 5:27 PM | 34 | 0.06 |
| Bushwick Av-Aberdeen St (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 1,776 | 1,899 | 353 | 1,422 | 1 | 1 | 25,725 | 6:00 PM | 178 | 598 | 3.0 | 0.30 | 4:34 PM | 12 | 0.02 |
| Bronx Park East (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 1,746 | 2,604 | 234 | 1,512 | 0 | 0 | 21,158 | 5:00 PM | 220 | 624 | 2.8 | 0.35 | 4:44 PM | 34 | 0.05 |
| Zerega Av (![6](/src/mta_od_data/bullets/6.svg)), Pelham Bay | 1,705 | 2,583 | 103 | 1,603 | 0 | 0 | 11,225 | 5:00 PM | 200 | 549 | 3.1 | 0.36 | 5:18 PM | 29 | 0.05 |
| 111 St (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 1,688 | 2,737 | 1,688 | 0 | 0 | 0 | 5,155 | 7:00 AM | 347 | 790 | 2.1 | 0.44 | 7:22 AM | 81 | 0.10 |
| Avenue U (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 1,686 | 2,100 | 1,373 | 313 | 0 | 0 | 6,610 | 7:00 AM | 234 | 705 | 2.4 | 0.33 | 8:24 AM | 34 | 0.05 |
| Beach 67 St (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 1,640 | 3,479 | 1,463 | 178 | 0 | 0 | 6,742 | 7:00 AM | 214 | 672 | 2.4 | 0.32 | 6:46 AM | 42 | 0.06 |
| 111 St (![A](/src/mta_od_data/bullets/A.svg)), Ozone Park | 1,633 | 2,648 | 0 | 1,633 | 0 | 0 | 4,885 | 6:00 PM | 255 | 712 | 2.3 | 0.36 | 5:15 PM | 63 | 0.09 |
| E 143 St-St Mary's St (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 1,625 | 1,211 | 1,332 | 292 | 0 | 0 | 30,204 | 8:00 AM | 197 | 520 | 3.1 | 0.38 | 7:42 AM | 19 | 0.04 |
| Middletown Rd (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 1,613 | 2,194 | 1,546 | 68 | 0 | 0 | 7,319 | 7:00 AM | 331 | 533 | 3.0 | 0.62 | 6:11 AM | 37 | 0.07 |
| Beach 67 St (![A](/src/mta_od_data/bullets/A.svg)), Far Rockaway | 1,562 | 3,295 | 152 | 1,410 | 0 | 0 | 5,960 | 5:00 PM | 192 | 638 | 2.4 | 0.30 | 6:10 PM | 39 | 0.06 |
| E 143 St-St Mary's St (![6](/src/mta_od_data/bullets/6.svg)), NB | 1,560 | 1,162 | 270 | 1,290 | 0 | 0 | 26,515 | 7:00 AM | 180 | 655 | 2.4 | 0.27 | 7:19 AM | 24 | 0.04 |
| 55 St (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 1,545 | 2,233 | 1,069 | 476 | 0 | 0 | 25,369 | 8:00 AM | 180 | 686 | 2.3 | 0.26 | 8:24 AM | 16 | 0.02 |
| Avenue U (![F](/src/mta_od_data/bullets/F.svg)), Coney Island | 1,529 | 1,916 | 246 | 1,283 | 0 | 0 | 4,998 | 6:00 PM | 166 | 734 | 2.1 | 0.23 | 6:05 PM | 34 | 0.05 |
| W 8 St-NY Aquarium (![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan F | 1,519 | 1,962 | 1,425 | 94 | 886 | 886 | 3,595 | 6:00 PM | 160 | 716 | 2.1 | 0.22 | 6:48 PM | 51 | 0.07 |
| Middletown Rd (![6](/src/mta_od_data/bullets/6.svg)), Pelham Bay | 1,487 | 2,018 | 56 | 1,431 | 0 | 0 | 6,784 | 5:00 PM | 197 | 593 | 2.5 | 0.33 | 5:21 PM | 31 | 0.05 |
| 55 St (![D](/src/mta_od_data/bullets/D.svg)), SB | 1,481 | 2,146 | 463 | 1,018 | 0 | 0 | 24,374 | 8:00 AM | 152 | 705 | 2.1 | 0.22 | 8:40 AM | 24 | 0.03 |
| 104 St (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 1,426 | 1,925 | 1,396 | 29 | 0 | 0 | 6,813 | 7:00 AM | 244 | 687 | 2.1 | 0.36 | 7:09 AM | 55 | 0.08 |
| 104 St (![A](/src/mta_od_data/bullets/A.svg)), Ozone Park | 1,360 | 1,837 | 29 | 1,331 | 0 | 0 | 6,488 | 5:00 PM | 186 | 650 | 2.1 | 0.29 | 5:51 PM | 45 | 0.07 |
| Whitlock Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 1,334 | 1,973 | 1,149 | 185 | 0 | 0 | 23,647 | 7:00 AM | 206 | 621 | 2.1 | 0.33 | 7:35 AM | 30 | 0.05 |
| Whitlock Av (![6](/src/mta_od_data/bullets/6.svg)), NB | 1,327 | 1,973 | 212 | 1,115 | 0 | 0 | 20,506 | 5:00 PM | 146 | 595 | 2.2 | 0.25 | 6:25 PM | 18 | 0.03 |
| Beach 60 St (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 1,259 | 3,312 | 1,100 | 159 | 0 | 0 | 5,819 | 7:00 AM | 159 | 667 | 1.9 | 0.24 | 6:44 AM | 32 | 0.05 |
| Avenue I (![F](/src/mta_od_data/bullets/F.svg)), SB | 1,233 | 2,065 | 340 | 892 | 0 | 0 | 10,799 | 7:00 AM | 124 | 718 | 1.7 | 0.17 | 7:49 AM | 18 | 0.03 |
| Avenue I (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 1,221 | 2,048 | 898 | 323 | 0 | 0 | 12,737 | 8:00 AM | 134 | 694 | 1.8 | 0.19 | 7:42 AM | 13 | 0.02 |
| Beach 60 St (![A](/src/mta_od_data/bullets/A.svg)), Far Rockaway | 1,154 | 3,020 | 134 | 1,020 | 0 | 0 | 5,091 | 5:00 PM | 122 | 576 | 2.0 | 0.21 | 5:38 PM | 19 | 0.03 |
| W 8 St-NY Aquarium (![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Coney Island F | 1,139 | 1,482 | 71 | 1,067 | 667 | 667 | 2,313 | 5:00 PM | 138 | 676 | 1.7 | 0.20 | 5:33 PM | 37 | 0.06 |
| Beach 25 St (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 1,110 | 2,878 | 1,032 | 78 | 0 | 0 | 4,045 | 7:00 AM | 165 | 775 | 1.4 | 0.21 | 6:39 AM | 33 | 0.04 |
| Rockaway Park-Beach 116 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 1,107 | 1,802 | 616 | 491 | 0 | 0 | 0 | 7:00 AM | 95 | 1,746 | 0.6 | 0.05 | 6:36 AM | 18 | 0.01 |
| Aqueduct Racetrack (![A](/src/mta_od_data/bullets/A.svg)) | 1,050 | 3,402 | 501 | 550 | 0 | 0 | 13,294 | 5:00 PM | 103 | 1,766 | 0.6 | 0.06 | 6:35 PM | 13 | 0.01 |
| Beach 25 St (![A](/src/mta_od_data/bullets/A.svg)), Far Rockaway | 1,018 | 2,634 | 67 | 950 | 0 | 0 | 3,442 | 6:00 PM | 115 | 853 | 1.2 | 0.13 | 5:44 PM | 18 | 0.02 |
| Cypress Hills (![J](/src/mta_od_data/bullets/J.svg)), Queens | 956 | 2,355 | 381 | 575 | 14 | 14 | 18,550 | 4:00 PM | 98 | 318 | 3.0 | 0.31 | 6:31 PM | 14 | 0.04 |
| Cypress Hills (![J](/src/mta_od_data/bullets/J.svg)), Manhattan | 943 | 2,321 | 587 | 355 | 14 | 14 | 19,061 | 7:00 AM | 118 | 321 | 2.9 | 0.37 | 7:38 AM | 18 | 0.06 |
| Bay Pkwy (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 915 | 1,335 | 740 | 175 | 0 | 0 | 12,321 | 7:00 AM | 148 | 644 | 1.4 | 0.23 | 7:56 AM | 17 | 0.03 |
| Aqueduct-N Conduit Av (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 877 | 1,545 | 799 | 78 | 169 | 169 | 13,045 | 7:00 AM | 127 | 677 | 1.3 | 0.19 | 5:31 PM | 23 | 0.03 |
| Bay Pkwy (![F](/src/mta_od_data/bullets/F.svg)), SB | 859 | 1,256 | 152 | 707 | 0 | 0 | 10,433 | 5:00 PM | 106 | 614 | 1.4 | 0.17 | 4:43 PM | 13 | 0.02 |
| Aqueduct-N Conduit Av (![A](/src/mta_od_data/bullets/A.svg)), Rockaways | 851 | 1,513 | 76 | 776 | 169 | 169 | 10,793 | 5:00 PM | 127 | 798 | 1.1 | 0.16 | 5:31 PM | 35 | 0.04 |
| Beach 36 St (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 579 | 1,619 | 536 | 44 | 0 | 0 | 5,033 | 7:00 AM | 90 | 733 | 0.8 | 0.12 | 6:41 AM | 18 | 0.02 |
| Beach 90 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)), Inbound | 560 | 1,341 | 537 | 23 | 0 | 0 | 1,096 | 7:00 AM | 82 | 718 | 0.8 | 0.11 | 6:42 AM | 24 | 0.03 |
| Beach 90 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)), Rockaway Park | 560 | 1,336 | 17 | 543 | 0 | 0 | 959 | 5:00 PM | 69 | 795 | 0.7 | 0.09 | 6:23 PM | 15 | 0.02 |
| Beach 44 St (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 542 | 1,165 | 475 | 66 | 0 | 0 | 5,503 | 7:00 AM | 74 | 691 | 0.8 | 0.11 | 6:42 AM | 15 | 0.02 |
| Beach 36 St (![A](/src/mta_od_data/bullets/A.svg)), Far Rockaway | 516 | 1,413 | 28 | 488 | 0 | 0 | 4,364 | 5:00 PM | 61 | 615 | 0.8 | 0.10 | 6:54 PM | 12 | 0.02 |
| Beach 44 St (![A](/src/mta_od_data/bullets/A.svg)), Far Rockaway | 482 | 1,033 | 54 | 427 | 0 | 0 | 4,798 | 5:00 PM | 50 | 623 | 0.8 | 0.08 | 5:41 PM | 8 | 0.01 |
| Beach 98 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)), Inbound | 321 | 682 | 308 | 13 | 0 | 0 | 811 | 7:00 AM | 41 | 466 | 0.7 | 0.09 | 6:41 AM | 12 | 0.03 |
| Beach 98 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)), Rockaway Park | 298 | 632 | 9 | 289 | 0 | 0 | 686 | 6:00 PM | 31 | 779 | 0.4 | 0.04 | 6:06 PM | 8 | 0.01 |
| Beach 105 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)), Inbound | 216 | 330 | 212 | 4 | 0 | 0 | 612 | 7:00 AM | 34 | 589 | 0.4 | 0.06 | 7:58 AM | 7 | 0.01 |
| Beach 105 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)), Rockaway Park | 204 | 310 | 0 | 204 | 0 | 0 | 491 | 5:00 PM | 23 | 632 | 0.3 | 0.04 | 8:14 AM | 6 | 0.01 |

</details>

## Charts

### Riders on and off by platform

<details open>
<summary>The chart</summary>

![Riders on and off by platform](by_platform-riders.svg)

</details>

### Riders on and off per m² of platform

<details open>
<summary>The chart</summary>

![Riders on and off per m² of platform](by_platform-per-m2.svg)

</details>

### Riders on and off in the peak hour per m² of platform

<details open>
<summary>The chart</summary>

![Riders on and off in the peak hour per m² of platform](by_platform-peak-per-m2.svg)

</details>

### Most riders on the platform at once

<details open>
<summary>The chart</summary>

![Most riders on the platform at once](by_platform-most-on-platform.svg)

</details>

### Most riders on the platform at once per m²

<details open>
<summary>The chart</summary>

![Most riders on the platform at once per m²](by_platform-most-on-platform-per-m2.svg)

</details>
