# Ridership by Platform

Average weekday riders with fare evaders, over 22 weekdays from 2025-09-16 to 2025-09-22 (as `raptor assign-range` routes them).
The 2019 column scales the OD data on these dates to 2019's counted station entries.
The peak hour is the hour, by when it starts, with the most riders in the Sep 2025 column on its trains there (getting on or off at a place, boarding a route, or joining a line), and those riders.
Platforms are from OpenStreetMap's subway routes (© OpenStreetMap contributors, ODbL), by `mta-od-data build platforms`.
A platform's area is its OpenStreetMap outline's, and its On + Off per m² is its riders getting on or off over the day, or the peak hour, per m² of it: how busy it is for its size, not how many stand on it at once.

Produced by `mta-od-data ridership --by platform --month 2025-09 --markdown-out src/mta_od_data/ridership/2025-09/by_platform.md`.

## Table

<details>
<summary>The table</summary>

| Platform | On + Off, Sep 2025 | On + Off, 2019 | On, Sep 2025 | Off, Sep 2025 | Transfers On + Off, Sep 2025 | Riders Transferring, Sep 2025 | Staying On, Sep 2025 | Peak Hour | On + Off in Peak Hour, Sep 2025 | Area (m²) | On + Off per m², Sep 2025 | On + Off in Peak Hour per m², Sep 2025 | Most On Platform At | Most On Platform, Sep 2025 | Most On Platform per m², Sep 2025 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 14 St-Union Sq (![L](/src/mta_od_data/bullets/L.svg)) | 184,353 | 213,957 | 92,519 | 91,834 | 152,204 | 152,204 | 86,882 | 5:00 PM | 17,885 | 1,268 | 145.4 | 14.11 | 5:21 PM | 977 | 0.77 |
| Grand Central-42 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Uptown | 184,170 | 241,276 | 81,016 | 103,154 | 99,252 | 76,584 | 133,761 | 5:00 PM | 20,150 | 1,164 | 158.2 | 17.31 | 9:04 AM | 1,182 | 1.02 |
| Times Sq-42 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Downtown | 174,719 | 233,326 | 78,176 | 96,543 | 133,586 | 126,425 | 88,268 | 8:00 AM | 19,366 | 1,121 | 155.9 | 17.28 | 8:40 AM | 854 | 0.76 |
| Grand Central-42 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Downtown | 170,050 | 223,926 | 92,408 | 77,642 | 84,357 | 68,501 | 143,594 | 8:00 AM | 18,801 | 1,159 | 146.7 | 16.22 | 9:17 AM | 684 | 0.59 |
| Times Sq-42 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown | 162,609 | 215,912 | 89,796 | 72,813 | 119,252 | 114,886 | 100,326 | 5:00 PM | 17,325 | 1,176 | 138.3 | 14.73 | 4:19 PM | 727 | 0.62 |
| Jackson Hts-Roosevelt Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 154,814 | 188,261 | 100,706 | 54,108 | 111,164 | 83,782 | 106,620 | 7:00 AM | 20,715 | 1,061 | 145.9 | 19.53 | 8:01 AM | 973 | 0.92 |
| Grand Central-42 St (![7](/src/mta_od_data/bullets/7.svg)) | 152,821 | 187,721 | 75,281 | 77,540 | 88,267 | 88,267 | 109,700 | 5:00 PM | 16,404 | 1,320 | 115.8 | 12.43 | 4:09 PM | 645 | 0.49 |
| Jackson Hts-Roosevelt Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 147,716 | 180,296 | 55,119 | 92,597 | 106,860 | 78,003 | 95,165 | 5:00 PM | 21,782 | 877 | 168.5 | 24.84 | 5:58 PM | 1,170 | 1.33 |
| Times Sq-42 St (![7](/src/mta_od_data/bullets/7.svg)) | 146,678 | 177,815 | 79,877 | 66,802 | 112,135 | 112,123 | 29,332 | 5:00 PM | 14,580 | 1,341 | 109.4 | 10.87 | 4:13 PM | 734 | 0.55 |
| 14 St-Union Sq (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Uptown | 137,165 | 177,713 | 87,889 | 49,276 | 98,010 | 80,186 | 137,348 | 5:00 PM | 14,152 | 989 | 138.7 | 14.31 | 9:06 AM | 552 | 0.56 |
| 14 St-Union Sq (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Downtown | 131,310 | 170,898 | 41,101 | 90,209 | 92,344 | 80,984 | 133,922 | 5:00 PM | 13,962 | 1,030 | 127.5 | 13.55 | 5:24 PM | 731 | 0.71 |
| Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 112,509 | 146,525 | 65,282 | 47,227 | 67,290 | 66,256 | 84,241 | 5:00 PM | 10,791 | 1,167 | 96.4 | 9.25 | 8:21 AM | 772 | 0.66 |
| Lexington Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | 106,807 | 142,516 | 49,118 | 57,689 | 57,975 | 57,947 | 170,923 | 8:00 AM | 10,902 | 967 | 110.5 | 11.27 | 8:25 AM | 682 | 0.71 |
| 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 106,069 | 136,028 | 46,707 | 59,363 | 70,263 | 66,686 | 93,152 | 5:00 PM | 11,868 | 1,060 | 100.1 | 11.20 | 5:54 PM | 681 | 0.64 |
| Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 103,967 | 134,716 | 41,352 | 62,615 | 57,155 | 56,660 | 78,663 | 5:00 PM | 10,774 | 1,221 | 85.1 | 8.82 | 6:24 PM | 542 | 0.44 |
| Fulton St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 103,529 | 144,872 | 52,134 | 51,395 | 56,636 | 56,636 | 125,141 | 5:00 PM | 10,501 | 1,461 | 70.9 | 7.19 | 8:11 AM | 615 | 0.42 |
| 125 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Downtown | 101,779 | 145,805 | 47,159 | 54,620 | 80,227 | 48,005 | 101,325 | 7:00 AM | 14,075 | 792 | 128.6 | 17.78 | 9:01 AM | 814 | 1.03 |
| 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 99,682 | 127,793 | 58,314 | 41,368 | 66,883 | 61,914 | 82,558 | 8:00 AM | 11,065 | 1,024 | 97.3 | 10.80 | 9:20 AM | 654 | 0.64 |
| Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 97,914 | 124,909 | 49,267 | 48,647 | 66,817 | 65,106 | 93,155 | 5:00 PM | 9,930 | 1,118 | 87.6 | 8.88 | 8:15 AM | 468 | 0.42 |
| 96 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Downtown | 96,891 | 129,193 | 52,585 | 44,306 | 66,040 | 36,610 | 93,037 | 8:00 AM | 12,088 | 728 | 133.0 | 16.60 | 6:04 PM | 629 | 0.86 |
| 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Uptown | 92,914 | 130,805 | 51,157 | 41,757 | 47,318 | 42,722 | 121,210 | 5:00 PM | 9,272 | 1,589 | 58.5 | 5.84 | 5:49 PM | 458 | 0.29 |
| Jay St-MetroTech (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 92,901 | 124,147 | 47,104 | 45,797 | 64,284 | 45,102 | 100,234 | 8:00 AM | 12,351 | 923 | 100.7 | 13.38 | 8:32 AM | 720 | 0.78 |
| 42 St-PABT (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown | 92,520 | 123,515 | 42,741 | 49,779 | 44,901 | 39,719 | 97,603 | 5:00 PM | 10,747 | 2,156 | 42.9 | 4.98 | 9:08 AM | 551 | 0.26 |
| 34 St-Penn Station (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown & Downtown | 87,034 | 129,420 | 43,594 | 43,440 | 3,149 | 3,132 | 163,134 | 5:00 PM | 9,221 | 775 | 112.3 | 11.90 | 4:26 PM | 477 | 0.62 |
| 59 St-Columbus Circle (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)), Downtown | 86,785 | 115,120 | 49,565 | 37,219 | 46,859 | 33,758 | 115,587 | 5:00 PM | 8,338 | 1,136 | 76.4 | 7.34 | 5:59 PM | 713 | 0.63 |
| Queensboro Plaza (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 86,670 | 102,354 | 41,584 | 45,086 | 73,840 | 42,860 | 105,155 | 8:00 AM | 10,686 | 1,023 | 84.7 | 10.45 | 2:23 PM | 553 | 0.54 |
| 34 St-Herald Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 85,500 | 118,646 | 40,023 | 45,477 | 43,086 | 41,332 | 101,256 | 5:00 PM | 7,883 | 1,129 | 75.7 | 6.98 | 8:42 AM | 551 | 0.49 |
| 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Downtown | 84,468 | 114,089 | 42,336 | 42,132 | 34,397 | 21,039 | 132,345 | 5:00 PM | 10,412 | 848 | 99.7 | 12.29 | 8:36 AM | 711 | 0.84 |
| 59 St-Columbus Circle (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)), Uptown | 82,626 | 110,809 | 35,948 | 46,678 | 41,641 | 29,788 | 108,752 | 8:00 AM | 6,823 | 1,122 | 73.6 | 6.08 | 5:04 PM | 468 | 0.42 |
| Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Uptown | 81,132 | 102,758 | 32,878 | 48,254 | 55,897 | 39,863 | 116,723 | 8:00 AM | 10,772 | 1,094 | 74.1 | 9.84 | 8:43 AM | 689 | 0.63 |
| W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Downtown | 80,655 | 102,375 | 38,266 | 42,389 | 53,723 | 44,737 | 115,784 | 5:00 PM | 10,856 | 883 | 91.3 | 12.29 | 4:41 PM | 534 | 0.60 |
| Jay St-MetroTech (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![F](/src/mta_od_data/bullets/F.svg)), Outbound | 79,791 | 107,090 | 39,028 | 40,763 | 52,189 | 38,565 | 102,634 | 5:00 PM | 9,731 | 899 | 88.8 | 10.83 | 3:53 PM | 509 | 0.57 |
| Lexington Av/63 St (![M](/src/mta_od_data/bullets/M.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Downtown | 79,314 | 102,416 | 26,384 | 52,929 | 62,875 | 50,089 | 98,925 | 8:00 AM | 9,695 | 1,027 | 77.2 | 9.44 | 9:02 AM | 883 | 0.86 |
| 125 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), The Bronx | 78,735 | 113,297 | 43,594 | 35,141 | 57,924 | 36,854 | 104,970 | 5:00 PM | 9,206 | 791 | 99.5 | 11.64 | 3:32 PM | 537 | 0.68 |
| Flushing-Main St (![7](/src/mta_od_data/bullets/7.svg)), ![7](/src/mta_od_data/bullets/7.svg) | 77,028 | 89,708 | 42,961 | 34,068 | 0 | 0 | 0 | 4:00 PM | 5,669 | 576 | 133.7 | 9.84 | 3:00 PM | 665 | 1.15 |
| Atlantic Av (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 76,704 | 95,459 | 28,649 | 48,055 | 62,065 | 50,242 | 73,074 | 8:00 AM | 12,109 | 1,109 | 69.2 | 10.92 | 8:51 AM | 826 | 0.74 |
| 34 St-Herald Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 74,873 | 105,821 | 42,618 | 32,255 | 28,055 | 28,038 | 117,267 | 5:00 PM | 8,908 | 1,168 | 64.1 | 7.63 | 5:56 PM | 475 | 0.41 |
| Lexington Av/63 St (![M](/src/mta_od_data/bullets/M.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Uptown & Queens | 73,240 | 95,699 | 51,989 | 21,252 | 53,716 | 46,944 | 100,953 | 5:00 PM | 9,727 | 1,070 | 68.4 | 9.09 | 4:44 PM | 917 | 0.86 |
| 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Downtown | 73,127 | 104,713 | 28,465 | 44,662 | 29,053 | 29,053 | 137,451 | 5:00 PM | 8,940 | 1,460 | 50.1 | 6.12 | 5:14 PM | 479 | 0.33 |
| 42 St-PABT (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown | 72,742 | 96,326 | 40,056 | 32,687 | 28,163 | 26,917 | 101,958 | 5:00 PM | 7,817 | 1,460 | 49.8 | 5.35 | 6:14 PM | 568 | 0.39 |
| 6 Av (![L](/src/mta_od_data/bullets/L.svg)) | 72,678 | 85,950 | 36,043 | 36,635 | 51,317 | 51,317 | 62,115 | 5:00 PM | 7,314 | 738 | 98.5 | 9.91 | 8:54 AM | 313 | 0.42 |
| 96 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown | 72,334 | 95,576 | 32,011 | 40,322 | 41,834 | 24,507 | 104,187 | 5:00 PM | 8,116 | 707 | 102.3 | 11.48 | 3:54 PM | 664 | 0.94 |
| 8 Av (![L](/src/mta_od_data/bullets/L.svg)) | 71,309 | 82,135 | 34,901 | 36,408 | 40,409 | 40,409 | 0 | 5:00 PM | 7,027 | 806 | 88.4 | 8.71 | 5:50 PM | 459 | 0.57 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown | 67,964 | 87,384 | 23,547 | 44,417 | 52,203 | 39,869 | 113,887 | 8:00 AM | 8,607 | 1,011 | 67.2 | 8.51 | 8:58 AM | 768 | 0.76 |
| Atlantic Av (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)), SB | 67,559 | 83,628 | 41,670 | 25,889 | 51,643 | 38,729 | 76,327 | 5:00 PM | 8,101 | 1,118 | 60.4 | 7.24 | 6:09 PM | 606 | 0.54 |
| 72 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown | 66,460 | 85,746 | 23,858 | 42,602 | 32,344 | 16,928 | 133,441 | 5:00 PM | 6,803 | 590 | 112.7 | 11.54 | 7:56 AM | 405 | 0.69 |
| 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Downtown | 65,942 | 86,702 | 36,687 | 29,256 | 27,664 | 27,664 | 145,426 | 5:00 PM | 8,287 | 851 | 77.5 | 9.74 | 6:03 PM | 408 | 0.48 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![E](/src/mta_od_data/bullets/E.svg)), Outbound | 65,201 | 84,131 | 42,789 | 22,412 | 48,451 | 37,992 | 120,387 | 5:00 PM | 7,962 | 997 | 65.4 | 7.98 | 5:17 PM | 585 | 0.59 |
| Bedford Av (![L](/src/mta_od_data/bullets/L.svg)) | 64,914 | 58,670 | 31,764 | 33,150 | 0 | 0 | 168,403 | 6:00 PM | 6,504 | 914 | 71.1 | 7.12 | 5:28 PM | 367 | 0.40 |
| Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | 64,907 | 85,045 | 28,991 | 35,916 | 46,552 | 46,552 | 129,073 | 5:00 PM | 6,021 | 976 | 66.5 | 6.17 | 9:02 AM | 403 | 0.41 |
| 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Uptown | 64,549 | 85,267 | 31,386 | 33,163 | 26,682 | 26,682 | 139,204 | 8:00 AM | 6,088 | 849 | 76.0 | 7.17 | 9:07 AM | 349 | 0.41 |
| Queensboro Plaza (![7](/src/mta_od_data/bullets/7.svg)), Outbound & Astoria | 64,463 | 76,237 | 33,662 | 30,802 | 50,797 | 31,338 | 119,206 | 5:00 PM | 8,736 | 1,024 | 63.0 | 8.53 | 3:54 PM | 578 | 0.56 |
| 14 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown | 63,896 | 83,195 | 38,874 | 25,022 | 45,862 | 37,314 | 109,099 | 5:00 PM | 7,052 | 818 | 78.1 | 8.62 | 5:59 PM | 336 | 0.41 |
| Atlantic Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan & Outbound | 63,855 | 83,263 | 34,875 | 28,980 | 46,496 | 46,496 | 74,803 | 8:00 AM | 6,473 | 819 | 78.0 | 7.90 | 7:32 AM | 359 | 0.44 |
| W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Uptown | 63,587 | 81,439 | 36,690 | 26,897 | 38,067 | 36,782 | 122,704 | 8:00 AM | 6,919 | 883 | 72.0 | 7.84 | 8:50 AM | 373 | 0.42 |
| Court Sq (![G](/src/mta_od_data/bullets/G.svg)) | 62,256 | 71,719 | 31,375 | 30,881 | 55,191 | 55,191 | 0 | 5:00 PM | 5,681 | 1,310 | 47.5 | 4.34 | 8:42 AM | 832 | 0.63 |
| 74 St-Broadway (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 60,836 | 69,406 | 12,128 | 48,709 | 51,919 | 51,919 | 59,323 | 7:00 AM | 6,420 | 964 | 63.1 | 6.66 | 7:17 AM | 615 | 0.64 |
| Fulton St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Downtown | 60,407 | 84,080 | 10,522 | 49,885 | 26,172 | 26,172 | 61,371 | 8:00 AM | 6,252 | 743 | 81.3 | 8.41 | 5:50 PM | 487 | 0.66 |
| 74 St-Broadway (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 58,401 | 67,113 | 43,906 | 14,495 | 48,744 | 48,695 | 74,808 | 5:00 PM | 7,317 | 830 | 70.4 | 8.82 | 4:49 PM | 473 | 0.57 |
| 51 St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 57,039 | 76,736 | 34,467 | 22,572 | 29,428 | 29,428 | 56,406 | 8:00 AM | 5,798 | 583 | 97.8 | 9.95 | 9:18 AM | 271 | 0.47 |
| 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Uptown | 56,749 | 77,372 | 26,991 | 29,758 | 7,681 | 7,681 | 140,832 | 8:00 AM | 6,663 | 848 | 66.9 | 7.85 | 8:47 AM | 467 | 0.55 |
| 59 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Downtown ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 56,743 | 75,755 | 31,486 | 25,257 | 36,005 | 36,005 | 98,877 | 5:00 PM | 5,496 | 510 | 111.2 | 10.77 | 5:35 PM | 284 | 0.56 |
| 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) | 56,683 | 70,527 | 28,204 | 28,479 | 1,075 | 537 | 74,174 | 8:00 AM | 5,909 | 1,423 | 39.8 | 4.15 | 5:19 PM | 629 | 0.44 |
| 51 St (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 56,130 | 75,568 | 25,692 | 30,438 | 28,857 | 28,857 | 60,686 | 8:00 AM | 5,922 | 585 | 96.0 | 10.12 | 8:27 AM | 339 | 0.58 |
| 34 St-Penn Station (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown & Downtown | 56,055 | 72,571 | 28,217 | 27,837 | 1,458 | 1,458 | 87,018 | 5:00 PM | 7,999 | 1,607 | 34.9 | 4.98 | 5:33 PM | 469 | 0.29 |
| Chambers St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown | 55,976 | 73,879 | 30,625 | 25,351 | 38,161 | 21,353 | 83,963 | 5:00 PM | 7,363 | 824 | 67.9 | 8.94 | 6:04 PM | 410 | 0.50 |
| Fulton St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Uptown | 55,784 | 77,456 | 45,564 | 10,220 | 20,711 | 20,711 | 73,714 | 5:00 PM | 6,816 | 771 | 72.4 | 8.84 | 6:47 PM | 444 | 0.58 |
| W 4 St-Wash Sq (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown | 55,250 | 72,415 | 26,189 | 29,061 | 38,467 | 36,862 | 75,874 | 8:00 AM | 5,271 | 883 | 62.6 | 5.97 | 5:55 PM | 334 | 0.38 |
| Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) | 55,194 | 72,080 | 27,112 | 28,083 | 40,799 | 40,799 | 28,501 | 5:00 PM | 5,807 | 1,119 | 49.3 | 5.19 | 9:10 AM | 488 | 0.44 |
| 14 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Downtown | 53,346 | 69,502 | 20,692 | 32,653 | 35,138 | 28,855 | 109,523 | 8:00 AM | 5,427 | 820 | 65.1 | 6.62 | 6:17 PM | 297 | 0.36 |
| DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 53,202 | 67,820 | 28,418 | 24,783 | 32,739 | 17,556 | 97,766 | 8:00 AM | 8,591 | 845 | 63.0 | 10.17 | 8:43 AM | 777 | 0.92 |
| 5 Av (![7](/src/mta_od_data/bullets/7.svg)) | 53,058 | 66,106 | 25,669 | 27,389 | 25,459 | 25,459 | 143,916 | 5:00 PM | 5,908 | 988 | 53.7 | 5.98 | 9:11 AM | 237 | 0.24 |
| 59 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Uptown ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 52,982 | 70,992 | 23,632 | 29,350 | 30,495 | 30,495 | 94,303 | 5:00 PM | 6,222 | 512 | 103.5 | 12.15 | 6:12 PM | 369 | 0.72 |
| W 4 St-Wash Sq (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown | 52,012 | 66,596 | 23,491 | 28,520 | 35,022 | 34,924 | 81,430 | 5:00 PM | 5,807 | 883 | 58.9 | 6.58 | 5:29 PM | 345 | 0.39 |
| 14 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown | 51,647 | 62,063 | 15,613 | 36,035 | 23,506 | 22,486 | 94,338 | 5:00 PM | 5,414 | 968 | 53.3 | 5.59 | 5:57 PM | 380 | 0.39 |
| DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)), SB | 51,618 | 65,822 | 23,900 | 27,718 | 30,597 | 16,485 | 95,715 | 6:00 PM | 6,574 | 852 | 60.6 | 7.72 | 5:54 PM | 576 | 0.68 |
| Myrtle-Wyckoff Avs (![L](/src/mta_od_data/bullets/L.svg)) | 51,438 | 57,050 | 26,190 | 25,248 | 17,922 | 17,922 | 62,272 | 5:00 PM | 4,319 | 925 | 55.6 | 4.67 | 4:49 PM | 330 | 0.36 |
| Grand Central-42 St (![S](/src/mta_od_data/bullets/S.svg)) | 50,585 | 67,851 | 31,420 | 19,165 | 16,849 | 16,846 | 0 | 5:00 PM | 5,840 | 1,958 | 25.8 | 2.98 | 5:40 PM | 372 | 0.19 |
| Times Sq-42 St (![S](/src/mta_od_data/bullets/S.svg)) | 50,585 | 67,851 | 19,165 | 31,420 | 32,855 | 32,855 | 0 | 5:00 PM | 6,007 | 823 | 61.5 | 7.30 | 5:14 PM | 440 | 0.54 |
| 72 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Downtown | 50,314 | 64,302 | 33,996 | 16,318 | 16,231 | 8,872 | 142,008 | 8:00 AM | 6,546 | 735 | 68.4 | 8.90 | 8:09 AM | 234 | 0.32 |
| Chambers St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 50,255 | 75,180 | 24,874 | 25,381 | 8,451 | 8,451 | 139,007 | 5:00 PM | 5,659 | 943 | 53.3 | 6.00 | 5:37 PM | 324 | 0.34 |
| Chambers St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Downtown | 50,033 | 66,395 | 21,798 | 28,235 | 32,038 | 18,291 | 80,613 | 8:00 AM | 7,877 | 820 | 61.1 | 9.61 | 8:29 AM | 567 | 0.69 |
| 34 St-Hudson Yards (![7](/src/mta_od_data/bullets/7.svg)) | 49,740 | 42,098 | 24,527 | 25,213 | 0 | 0 | 0 | 5:00 PM | 5,981 | 1,910 | 26.0 | 3.13 | 5:08 PM | 263 | 0.14 |
| Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Downtown | 49,141 | 60,138 | 30,571 | 18,570 | 23,492 | 23,390 | 135,479 | 5:00 PM | 5,652 | 1,142 | 43.0 | 4.95 | 5:33 PM | 423 | 0.37 |
| Hoyt-Schermerhorn Sts (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![G](/src/mta_od_data/bullets/G.svg)), NB G & Queens | 48,704 | 60,279 | 26,007 | 22,697 | 36,785 | 23,796 | 95,478 | 5:00 PM | 5,764 | 1,303 | 37.4 | 4.42 | 4:30 PM | 580 | 0.45 |
| Sutphin Blvd-Archer Av-JFK Airport (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), ![E](/src/mta_od_data/bullets/E.svg) | 48,413 | 52,331 | 23,991 | 24,422 | 11,359 | 11,296 | 36,576 | 5:00 PM | 4,787 | 991 | 48.9 | 4.83 | 5:18 PM | 429 | 0.43 |
| Fulton St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 48,343 | 68,772 | 24,985 | 23,357 | 16,848 | 16,848 | 95,899 | 5:00 PM | 4,775 | 798 | 60.6 | 5.98 | 9:09 AM | 237 | 0.30 |
| 14 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown | 46,713 | 55,810 | 33,166 | 13,547 | 19,706 | 19,363 | 88,517 | 5:00 PM | 4,642 | 970 | 48.2 | 4.79 | 3:06 PM | 234 | 0.24 |
| 34 St-Penn Station (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown | 45,658 | 57,995 | 28,670 | 16,987 | 995 | 995 | 53,066 | 8:00 AM | 4,268 | 739 | 61.8 | 5.78 | 6:12 PM | 362 | 0.49 |
| Hoyt-Schermerhorn Sts (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![G](/src/mta_od_data/bullets/G.svg)), Manhattan & SB G | 45,169 | 56,339 | 20,778 | 24,391 | 34,988 | 22,898 | 98,141 | 8:00 AM | 6,067 | 1,332 | 33.9 | 4.55 | 8:56 AM | 499 | 0.37 |
| 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 44,947 | 57,456 | 22,052 | 22,895 | 15,876 | 9,306 | 102,522 | 8:00 AM | 4,932 | 1,134 | 39.6 | 4.35 | 8:51 AM | 442 | 0.39 |
| 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) | 43,915 | 57,413 | 22,183 | 21,732 | 49 | 24 | 31,876 | 8:00 AM | 5,135 | 1,425 | 30.8 | 3.60 | 5:37 PM | 586 | 0.41 |
| 86 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Downtown ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 43,186 | 53,587 | 27,872 | 15,314 | 12,668 | 12,668 | 96,262 | 8:00 AM | 5,017 | 611 | 70.7 | 8.21 | 5:29 PM | 333 | 0.55 |
| Park Pl (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 42,942 | 62,839 | 21,412 | 21,531 | 9,675 | 9,671 | 116,674 | 5:00 PM | 4,913 | 882 | 48.7 | 5.57 | 9:04 AM | 268 | 0.30 |
| 59 St-Columbus Circle (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 42,895 | 56,795 | 21,177 | 21,718 | 20,470 | 20,470 | 57,141 | 5:00 PM | 4,013 | 658 | 65.2 | 6.10 | 5:12 PM | 223 | 0.34 |
| 34 St-Penn Station (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown | 42,882 | 54,282 | 17,067 | 25,816 | 477 | 477 | 53,278 | 4:00 PM | 3,518 | 741 | 57.9 | 4.75 | 4:39 PM | 314 | 0.42 |
| 86 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Uptown ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) | 42,123 | 51,618 | 11,287 | 30,835 | 10,861 | 10,861 | 87,100 | 5:00 PM | 4,664 | 607 | 69.3 | 7.68 | 5:43 PM | 395 | 0.65 |
| Franklin Av-Medgar Evers College (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 41,701 | 55,964 | 21,864 | 19,837 | 28,156 | 17,550 | 68,582 | 8:00 AM | 6,825 | 685 | 60.9 | 9.97 | 8:34 AM | 633 | 0.92 |
| Forest Hills-71 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 41,586 | 54,466 | 31,237 | 10,348 | 16,299 | 9,848 | 88,790 | 8:00 AM | 5,268 | 822 | 50.6 | 6.41 | 8:31 AM | 244 | 0.30 |
| 59 St-Columbus Circle (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 41,542 | 54,985 | 18,864 | 22,678 | 15,752 | 15,752 | 63,421 | 5:00 PM | 4,140 | 769 | 54.0 | 5.38 | 8:44 AM | 261 | 0.34 |
| 125 St (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)), Uptown | 40,115 | 55,988 | 15,407 | 24,707 | 17,404 | 9,556 | 87,665 | 5:00 PM | 4,528 | 845 | 47.5 | 5.36 | 5:35 PM | 426 | 0.50 |
| 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 39,759 | 50,795 | 19,234 | 20,525 | 8,000 | 5,368 | 91,847 | 5:00 PM | 4,660 | 1,130 | 35.2 | 4.12 | 5:44 PM | 325 | 0.29 |
| Forest Hills-71 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 39,056 | 51,141 | 9,144 | 29,913 | 14,132 | 8,764 | 80,299 | 5:00 PM | 4,583 | 851 | 45.9 | 5.38 | 6:39 PM | 264 | 0.31 |
| 36 St (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 39,019 | 45,593 | 23,377 | 15,643 | 24,855 | 13,386 | 90,158 | 8:00 AM | 4,763 | 810 | 48.1 | 5.88 | 7:17 AM | 357 | 0.44 |
| Queens Plaza (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 38,944 | 46,284 | 22,574 | 16,369 | 22,900 | 11,735 | 124,661 | 8:00 AM | 6,494 | 1,374 | 28.3 | 4.73 | 9:44 AM | 553 | 0.40 |
| Jamaica Center-Parsons/Archer (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), ![E](/src/mta_od_data/bullets/E.svg) | 36,731 | 51,953 | 22,346 | 14,386 | 5,001 | 5,001 | 0 | 8:00 AM | 3,417 | 1,458 | 25.2 | 2.34 | 7:56 AM | 378 | 0.26 |
| Brooklyn Bridge-City Hall (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Uptown | 35,205 | 49,785 | 26,573 | 8,632 | 12,864 | 8,517 | 110,645 | 5:00 PM | 3,745 | 568 | 62.0 | 6.60 | 5:49 AM | 213 | 0.38 |
| 59 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Downtown ![6](/src/mta_od_data/bullets/6.svg) | 34,977 | 44,760 | 12,091 | 22,887 | 27,315 | 27,315 | 66,887 | 5:00 PM | 3,877 | 605 | 57.8 | 6.41 | 6:08 PM | 272 | 0.45 |
| Wall St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 34,278 | 56,187 | 16,750 | 17,527 | 0 | 0 | 85,749 | 5:00 PM | 4,140 | 454 | 75.6 | 9.13 | 5:58 PM | 318 | 0.70 |
| Franklin Av-Medgar Evers College (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Outbound | 33,847 | 45,504 | 14,990 | 18,857 | 20,032 | 13,301 | 64,148 | 6:00 PM | 3,978 | 690 | 49.1 | 5.77 | 6:11 PM | 452 | 0.65 |
| 125 St (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)), Downtown | 33,500 | 47,017 | 21,538 | 11,962 | 11,331 | 6,520 | 99,507 | 8:00 AM | 4,406 | 853 | 39.3 | 5.16 | 7:47 AM | 554 | 0.65 |
| Kew Gardens-Union Tpke (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 33,398 | 46,000 | 23,756 | 9,642 | 13,153 | 7,283 | 73,370 | 8:00 AM | 4,960 | 833 | 40.1 | 5.95 | 8:59 AM | 247 | 0.30 |
| 149 St-Hostos (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 32,874 | 48,953 | 16,709 | 16,166 | 28,135 | 21,635 | 51,715 | 5:00 PM | 3,830 | 487 | 67.5 | 7.86 | 5:00 PM | 521 | 1.07 |
| Bleecker St (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 32,634 | 40,833 | 27,539 | 5,095 | 19,594 | 19,594 | 24,186 | 8:00 AM | 3,020 | 588 | 55.5 | 5.14 | 8:53 AM | 226 | 0.38 |
| 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) | 31,876 | 43,063 | 16,174 | 15,702 | 0 | 0 | 0 | 8:00 AM | 3,641 | 1,426 | 22.4 | 2.55 | 7:46 AM | 360 | 0.25 |
| Delancey St-Essex St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Brooklyn | 31,749 | 40,581 | 18,020 | 13,729 | 19,264 | 13,993 | 32,980 | 5:00 PM | 4,552 | 808 | 39.3 | 5.64 | 5:36 PM | 568 | 0.70 |
| 36 St (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)), SB | 31,629 | 36,637 | 11,867 | 19,762 | 17,551 | 9,734 | 89,460 | 5:00 PM | 4,229 | 862 | 36.7 | 4.90 | 5:15 PM | 447 | 0.52 |
| Broadway Junction (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 31,622 | 43,524 | 21,698 | 9,924 | 27,833 | 26,273 | 39,748 | 7:00 AM | 4,655 | 1,247 | 25.4 | 3.73 | 6:31 AM | 385 | 0.31 |
| 14 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Uptown | 31,276 | 38,892 | 15,242 | 16,034 | 18,655 | 18,655 | 60,822 | 8:00 AM | 2,831 | 613 | 51.1 | 4.62 | 3:46 PM | 142 | 0.23 |
| Broadway Junction (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Outbound | 31,251 | 42,714 | 9,196 | 22,054 | 27,608 | 26,254 | 37,050 | 5:00 PM | 3,885 | 1,164 | 26.9 | 3.34 | 4:36 PM | 356 | 0.31 |
| Bleecker St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 31,077 | 38,243 | 4,626 | 26,451 | 18,177 | 18,177 | 19,251 | 5:00 PM | 3,540 | 578 | 53.8 | 6.13 | 5:31 PM | 292 | 0.50 |
| Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Downtown | 30,887 | 40,118 | 11,673 | 19,214 | 7,882 | 7,882 | 83,007 | 5:00 PM | 3,439 | 727 | 42.5 | 4.73 | 4:10 PM | 249 | 0.34 |
| Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Uptown | 30,622 | 39,527 | 17,548 | 13,074 | 8,722 | 8,539 | 72,854 | 9:00 AM | 2,795 | 731 | 41.9 | 3.83 | 9:26 AM | 206 | 0.28 |
| Crown Hts-Utica Av (![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 30,526 | 42,873 | 23,852 | 6,674 | 10,672 | 5,406 | 15,140 | 7:00 AM | 4,446 | 821 | 37.2 | 5.41 | 8:47 AM | 638 | 0.78 |
| 59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 29,759 | 34,532 | 17,032 | 12,727 | 18,040 | 10,809 | 45,494 | 7:00 AM | 4,439 | 849 | 35.1 | 5.23 | 8:37 AM | 486 | 0.57 |
| 59 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Uptown ![6](/src/mta_od_data/bullets/6.svg) | 29,665 | 38,827 | 15,808 | 13,857 | 20,874 | 20,874 | 72,521 | 5:00 PM | 2,779 | 611 | 48.6 | 4.55 | 7:00 PM | 189 | 0.31 |
| Court Sq-23 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Outbound | 29,539 | 35,648 | 11,943 | 17,596 | 16,884 | 16,884 | 96,144 | 5:00 PM | 4,245 | 893 | 33.1 | 4.75 | 5:25 PM | 381 | 0.43 |
| Flushing-Main St (![7](/src/mta_od_data/bullets/7.svg)), ![7X](/src/mta_od_data/bullets/7X.svg) | 29,338 | 35,627 | 11,069 | 18,269 | 0 | 0 | 0 | 5:00 PM | 5,197 | 556 | 52.8 | 9.35 | 5:34 PM | 612 | 1.10 |
| Court Sq-23 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 29,250 | 35,231 | 17,007 | 12,243 | 16,360 | 16,360 | 108,984 | 8:00 AM | 4,224 | 904 | 32.3 | 4.67 | 9:13 AM | 274 | 0.30 |
| Lorimer St (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 29,196 | 31,877 | 18,915 | 10,281 | 18,369 | 18,369 | 74,663 | 8:00 AM | 3,901 | 610 | 47.8 | 6.39 | 8:20 AM | 233 | 0.38 |
| Brooklyn Bridge-City Hall (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Downtown | 29,117 | 41,459 | 6,309 | 22,808 | 7,900 | 5,646 | 104,947 | 8:00 AM | 3,232 | 555 | 52.5 | 5.83 | 9:01 AM | 167 | 0.30 |
| Lorimer St (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 29,014 | 31,689 | 10,764 | 18,250 | 17,633 | 17,633 | 71,414 | 5:00 PM | 3,609 | 765 | 37.9 | 4.72 | 5:41 PM | 261 | 0.34 |
| 57 St (![M](/src/mta_od_data/bullets/M.svg)) | 28,887 | 34,837 | 13,957 | 14,930 | 659 | 329 | 122,439 | 5:00 PM | 2,811 | 1,543 | 18.7 | 1.82 | 8:30 AM | 227 | 0.15 |
| 161 St-Yankee Stadium (![4](/src/mta_od_data/bullets/4.svg)), NB | 28,031 | 39,621 | 7,279 | 20,751 | 13,923 | 13,923 | 43,029 | 6:00 PM | 3,552 | 624 | 44.9 | 5.69 | 6:02 PM | 406 | 0.65 |
| Atlantic Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 27,856 | 36,422 | 15,314 | 12,543 | 22,620 | 22,620 | 27,074 | 8:00 AM | 3,455 | 854 | 32.6 | 4.04 | 8:20 AM | 250 | 0.29 |
| 145 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Downtown | 27,498 | 39,916 | 13,363 | 14,134 | 17,625 | 15,196 | 37,555 | 8:00 AM | 4,052 | 1,488 | 18.5 | 2.72 | 8:48 AM | 715 | 0.48 |
| Myrtle Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Manhattan | 27,123 | 36,042 | 15,611 | 11,512 | 16,164 | 8,729 | 32,355 | 8:00 AM | 5,352 | 649 | 41.8 | 8.25 | 8:31 AM | 465 | 0.72 |
| 168 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 26,867 | 34,094 | 22,718 | 4,149 | 13,581 | 12,296 | 27,898 | 8:00 AM | 2,556 | 852 | 31.6 | 3.00 | 7:22 AM | 315 | 0.37 |
| East Broadway (![F](/src/mta_od_data/bullets/F.svg)) | 26,789 | 31,829 | 13,144 | 13,645 | 0 | 0 | 109,952 | 5:00 PM | 2,377 | 1,092 | 24.5 | 2.18 | 5:50 PM | 178 | 0.16 |
| 1 Av (![L](/src/mta_od_data/bullets/L.svg)), Brooklyn | 26,339 | 22,041 | 9,209 | 17,130 | 0 | 0 | 98,766 | 5:00 PM | 2,991 | 543 | 48.5 | 5.51 | 5:47 PM | 199 | 0.37 |
| South Ferry (![1](/src/mta_od_data/bullets/1.svg)) | 26,270 | 38,832 | 13,816 | 12,453 | 3,614 | 3,614 | 0 | 5:00 PM | 2,928 | 568 | 46.3 | 5.16 | 5:06 PM | 228 | 0.40 |
| Junction Blvd (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 26,235 | 26,712 | 21,674 | 4,561 | 2,758 | 1,745 | 83,337 | 7:00 AM | 4,275 | 784 | 33.5 | 5.45 | 7:52 AM | 355 | 0.45 |
| Mets-Willets Point (![7](/src/mta_od_data/bullets/7.svg)), Outbound & Manhattan | 26,234 | 25,845 | 7,855 | 18,379 | 13,995 | 7,226 | 55,635 | 2:00 PM | 3,803 | 1,292 | 20.3 | 2.94 | 5:40 PM | 392 | 0.30 |
| Astoria-Ditmars Blvd (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 26,205 | 40,000 | 13,256 | 12,949 | 0 | 0 | 0 | 8:00 AM | 2,543 | 955 | 27.4 | 2.66 | 5:39 PM | 266 | 0.28 |
| 14 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Downtown | 26,111 | 32,418 | 11,646 | 14,466 | 13,091 | 13,091 | 63,102 | 5:00 PM | 3,195 | 611 | 42.7 | 5.23 | 5:39 PM | 218 | 0.36 |
| York St (![F](/src/mta_od_data/bullets/F.svg)) | 26,039 | 28,702 | 12,753 | 13,286 | 0 | 0 | 100,170 | 5:00 PM | 2,749 | 1,184 | 22.0 | 2.32 | 5:52 PM | 193 | 0.16 |
| Queens Plaza (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 25,737 | 29,391 | 9,731 | 16,006 | 9,720 | 5,145 | 109,725 | 5:00 PM | 3,336 | 1,331 | 19.3 | 2.51 | 5:47 PM | 290 | 0.22 |
| Court Sq (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 25,736 | 29,091 | 15,895 | 9,841 | 17,227 | 17,227 | 77,139 | 5:00 PM | 3,213 | 694 | 37.1 | 4.63 | 5:42 PM | 291 | 0.42 |
| 23 St-Baruch College (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 25,601 | 36,464 | 14,801 | 10,800 | 0 | 0 | 54,379 | 5:00 PM | 2,650 | 610 | 41.9 | 4.34 | 8:41 AM | 104 | 0.17 |
| Broadway Junction (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 25,512 | 33,658 | 15,472 | 10,040 | 23,524 | 23,524 | 14,641 | 7:00 AM | 3,042 | 1,124 | 22.7 | 2.71 | 7:34 AM | 217 | 0.19 |
| 77 St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 25,412 | 29,654 | 19,828 | 5,584 | 24 | 24 | 58,277 | 8:00 AM | 2,835 | 564 | 45.1 | 5.03 | 3:24 PM | 173 | 0.31 |
| Atlantic Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Outbound | 25,372 | 33,144 | 13,533 | 11,839 | 19,745 | 19,745 | 29,866 | 5:00 PM | 3,318 | 763 | 33.2 | 4.35 | 5:57 PM | 259 | 0.34 |
| 23 St-Baruch College (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 25,075 | 35,768 | 10,308 | 14,767 | 0 | 0 | 61,388 | 8:00 AM | 2,622 | 612 | 40.9 | 4.28 | 9:01 AM | 201 | 0.33 |
| 161 St-Yankee Stadium (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 25,059 | 35,111 | 17,916 | 7,144 | 11,795 | 11,795 | 46,555 | 7:00 AM | 2,051 | 773 | 32.4 | 2.65 | 9:25 PM | 310 | 0.40 |
| Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 25,000 | 32,527 | 17,498 | 7,501 | 7,519 | 3,875 | 27,018 | 7:00 AM | 3,525 | 692 | 36.1 | 5.09 | 8:54 AM | 373 | 0.54 |
| 23 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Uptown | 24,983 | 33,308 | 14,674 | 10,308 | 0 | 0 | 65,756 | 8:00 AM | 3,161 | 606 | 41.2 | 5.22 | 8:50 AM | 273 | 0.45 |
| Court Sq (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 24,897 | 27,865 | 9,071 | 15,826 | 16,807 | 16,807 | 69,734 | 8:00 AM | 3,270 | 687 | 36.2 | 4.76 | 5:46 AM | 243 | 0.35 |
| 5 Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Queens | 24,730 | 40,996 | 9,442 | 15,288 | 8,057 | 4,100 | 93,179 | 8:00 AM | 3,154 | 683 | 36.2 | 4.62 | 5:42 PM | 342 | 0.50 |
| Canarsie-Rockaway Pkwy (![L](/src/mta_od_data/bullets/L.svg)) | 24,619 | 35,205 | 12,846 | 11,773 | 9 | 5 | 0 | 7:00 AM | 2,553 | 1,431 | 17.2 | 1.78 | 7:13 AM | 293 | 0.20 |
| 145 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 24,533 | 34,631 | 14,154 | 10,380 | 14,617 | 13,587 | 44,160 | 7:00 AM | 2,683 | 1,472 | 16.7 | 1.82 | 8:04 AM | 275 | 0.19 |
| Junction Blvd (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 24,507 | 24,540 | 4,098 | 20,410 | 1,356 | 1,044 | 80,926 | 5:00 PM | 3,362 | 763 | 32.1 | 4.41 | 5:19 PM | 246 | 0.32 |
| 68 St-Hunter College (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 24,388 | 29,780 | 18,028 | 6,360 | 119 | 119 | 71,746 | 5:00 PM | 2,492 | 512 | 47.6 | 4.86 | 6:02 PM | 165 | 0.32 |
| 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 24,065 | 25,894 | 8,211 | 15,854 | 91 | 91 | 49,207 | 5:00 PM | 2,415 | 571 | 42.2 | 4.23 | 9:38 AM | 156 | 0.27 |
| 33 St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 24,064 | 33,743 | 9,939 | 14,125 | 0 | 0 | 69,442 | 8:00 AM | 2,794 | 565 | 42.6 | 4.94 | 8:59 AM | 198 | 0.35 |
| 1 Av (![L](/src/mta_od_data/bullets/L.svg)), West Side | 24,048 | 20,196 | 15,700 | 8,349 | 0 | 0 | 102,155 | 8:00 AM | 3,169 | 544 | 44.2 | 5.82 | 8:34 AM | 109 | 0.20 |
| 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 24,023 | 25,847 | 15,458 | 8,564 | 91 | 91 | 60,680 | 5:00 PM | 2,549 | 562 | 42.7 | 4.53 | 5:16 PM | 151 | 0.27 |
| 23 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)), Downtown | 23,957 | 31,796 | 9,517 | 14,440 | 0 | 0 | 68,051 | 5:00 PM | 3,115 | 636 | 37.7 | 4.90 | 5:17 PM | 211 | 0.33 |
| Broadway Junction (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Manhattan | 23,876 | 32,328 | 7,645 | 16,232 | 22,739 | 22,739 | 11,603 | 7:00 AM | 2,683 | 687 | 34.8 | 3.91 | 7:32 AM | 281 | 0.41 |
| 77 St (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 23,698 | 27,619 | 4,760 | 18,938 | 24 | 24 | 56,651 | 8:00 AM | 2,549 | 560 | 42.3 | 4.55 | 7:29 AM | 221 | 0.39 |
| 168 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 23,680 | 29,957 | 3,911 | 19,769 | 10,724 | 10,600 | 27,601 | 8:00 AM | 2,094 | 853 | 27.8 | 2.45 | 5:20 PM | 247 | 0.29 |
| 33 St (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 23,544 | 33,064 | 13,945 | 9,598 | 0 | 0 | 62,913 | 5:00 PM | 2,708 | 564 | 41.7 | 4.80 | 8:44 AM | 113 | 0.20 |
| 68 St-Hunter College (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 23,538 | 28,668 | 5,399 | 18,139 | 119 | 119 | 70,190 | 8:00 AM | 2,783 | 511 | 46.0 | 5.44 | 8:31 AM | 202 | 0.40 |
| Nevins St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Outbound | 23,515 | 31,594 | 10,919 | 12,597 | 15,307 | 7,795 | 75,432 | 6:00 PM | 2,855 | 814 | 28.9 | 3.51 | 4:54 PM | 247 | 0.30 |
| Broadway Junction (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 23,501 | 31,075 | 9,710 | 13,790 | 21,594 | 21,565 | 13,921 | 5:00 PM | 2,424 | 636 | 37.0 | 3.81 | 4:45 PM | 211 | 0.33 |
| 149 St-Hostos (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 23,307 | 34,693 | 10,335 | 12,972 | 18,510 | 18,217 | 60,209 | 8:00 AM | 2,154 | 524 | 44.5 | 4.11 | 2:57 PM | 242 | 0.46 |
| 86 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Downtown ![6](/src/mta_od_data/bullets/6.svg) | 23,212 | 29,486 | 15,320 | 7,892 | 13,190 | 13,190 | 48,542 | 8:00 AM | 3,600 | 513 | 45.3 | 7.02 | 8:46 AM | 266 | 0.52 |
| Jamaica Center-Parsons/Archer (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 23,165 | 33,215 | 8,789 | 14,377 | 5,001 | 5,001 | 0 | 6:00 PM | 2,311 | 1,456 | 15.9 | 1.59 | 6:02 PM | 351 | 0.24 |
| Sutphin Blvd-Archer Av-JFK Airport (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg) | 23,095 | 27,268 | 14,513 | 8,582 | 11,233 | 11,233 | 20,278 | 5:00 PM | 2,670 | 978 | 23.6 | 2.73 | 6:49 AM | 358 | 0.37 |
| Metropolitan Av (![G](/src/mta_od_data/bullets/G.svg)), Queens | 23,091 | 25,455 | 11,094 | 11,996 | 18,205 | 18,205 | 21,420 | 8:00 AM | 2,154 | 756 | 30.6 | 2.85 | 8:57 AM | 196 | 0.26 |
| 161 St-Yankee Stadium (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), NB | 23,063 | 33,489 | 8,071 | 14,992 | 13,691 | 13,691 | 24,756 | 5:00 PM | 2,487 | 1,277 | 18.1 | 1.95 | 5:59 PM | 455 | 0.36 |
| Metropolitan Av (![G](/src/mta_od_data/bullets/G.svg)), SB | 22,615 | 24,939 | 10,883 | 11,731 | 17,797 | 17,797 | 20,488 | 6:00 PM | 2,261 | 826 | 27.4 | 2.74 | 6:08 PM | 185 | 0.22 |
| 34 St-Penn Station (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown | 22,535 | 32,498 | 16,124 | 6,412 | 2,859 | 2,859 | 47,043 | 5:00 PM | 2,304 | 497 | 45.3 | 4.63 | 8:57 AM | 168 | 0.34 |
| 50 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 22,535 | 29,751 | 9,820 | 12,715 | 0 | 0 | 76,279 | 5:00 PM | 2,371 | 996 | 22.6 | 2.38 | 8:24 AM | 184 | 0.18 |
| Delancey St-Essex St (![F](/src/mta_od_data/bullets/F.svg)), Brooklyn | 22,429 | 26,512 | 7,696 | 14,733 | 7,642 | 7,642 | 55,704 | 5:00 PM | 2,456 | 1,002 | 22.4 | 2.45 | 6:17 PM | 335 | 0.33 |
| Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), SB | 22,287 | 28,807 | 5,987 | 16,299 | 4,673 | 2,452 | 26,932 | 5:00 PM | 2,680 | 837 | 26.6 | 3.20 | 5:50 PM | 456 | 0.54 |
| 161 St-Yankee Stadium (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 22,284 | 31,975 | 15,971 | 6,312 | 12,027 | 12,027 | 26,388 | 8:00 AM | 1,861 | 1,260 | 17.7 | 1.48 | 7:57 AM | 304 | 0.24 |
| Broadway Junction (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Outbound | 21,919 | 29,842 | 15,288 | 6,631 | 20,874 | 20,863 | 11,689 | 5:00 PM | 2,591 | 750 | 29.2 | 3.45 | 5:03 PM | 261 | 0.35 |
| 3 Av-149 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 21,907 | 32,574 | 15,798 | 6,109 | 5,955 | 3,023 | 57,382 | 7:00 AM | 4,203 | 556 | 39.4 | 7.56 | 8:15 AM | 302 | 0.54 |
| Kew Gardens-Union Tpke (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Jamaica | 21,848 | 31,012 | 3,913 | 17,935 | 2,490 | 1,951 | 69,458 | 4:00 PM | 2,606 | 857 | 25.5 | 3.04 | 4:39 PM | 258 | 0.30 |
| Delancey St-Essex St (![F](/src/mta_od_data/bullets/F.svg)), Uptown | 21,590 | 25,242 | 12,572 | 9,018 | 6,823 | 6,823 | 55,690 | 6:00 PM | 1,785 | 1,414 | 15.3 | 1.26 | 8:38 AM | 184 | 0.13 |
| Crown Hts-Utica Av (![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg)), Outbound | 21,545 | 30,161 | 3,623 | 17,921 | 4,865 | 2,503 | 15,067 | 4:00 PM | 2,930 | 807 | 26.7 | 3.63 | 4:09 PM | 357 | 0.44 |
| Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Brooklyn | 21,518 | 28,171 | 7,794 | 13,724 | 0 | 0 | 51,644 | 5:00 PM | 2,250 | 688 | 31.3 | 3.27 | 5:56 PM | 258 | 0.38 |
| Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Uptown | 21,166 | 27,714 | 13,130 | 8,037 | 357 | 178 | 52,280 | 8:00 AM | 2,090 | 684 | 31.0 | 3.06 | 9:21 AM | 183 | 0.27 |
| Bowling Green (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Uptown | 21,018 | 32,935 | 15,760 | 5,258 | 124 | 62 | 57,274 | 5:00 PM | 2,658 | 1,154 | 18.2 | 2.30 | 6:45 PM | 155 | 0.13 |
| 86 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)), Uptown ![6](/src/mta_od_data/bullets/6.svg) | 20,799 | 26,064 | 9,549 | 11,250 | 10,359 | 10,359 | 50,161 | 5:00 PM | 2,351 | 515 | 40.4 | 4.56 | 4:54 PM | 192 | 0.37 |
| 50 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 20,711 | 27,579 | 11,557 | 9,154 | 0 | 0 | 69,164 | 5:00 PM | 2,480 | 1,084 | 19.1 | 2.29 | 8:14 AM | 131 | 0.12 |
| 59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)), SB | 20,644 | 23,178 | 8,379 | 12,265 | 9,317 | 6,447 | 47,518 | 6:00 PM | 3,050 | 848 | 24.3 | 3.60 | 5:09 PM | 503 | 0.59 |
| 149 St-Hostos (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 20,576 | 30,539 | 9,301 | 11,275 | 15,263 | 15,263 | 53,196 | 8:00 AM | 1,784 | 842 | 24.4 | 2.12 | 7:41 AM | 154 | 0.18 |
| Bowling Green (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Downtown | 20,518 | 32,203 | 4,833 | 15,684 | 0 | 0 | 44,985 | 8:00 AM | 2,495 | 1,013 | 20.3 | 2.46 | 5:53 PM | 174 | 0.17 |
| 34 St-Penn Station (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Downtown | 20,420 | 29,446 | 6,351 | 14,069 | 256 | 256 | 51,449 | 5:00 PM | 2,433 | 497 | 41.1 | 4.90 | 5:33 PM | 262 | 0.53 |
| High St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | 20,182 | 25,783 | 9,965 | 10,216 | 4 | 2 | 177,412 | 5:00 PM | 2,137 | 791 | 25.5 | 2.70 | 5:55 PM | 143 | 0.18 |
| Canal St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown | 20,116 | 29,661 | 12,705 | 7,410 | 3,838 | 1,951 | 86,446 | 5:00 PM | 2,257 | 1,265 | 15.9 | 1.78 | 9:28 AM | 202 | 0.16 |
| 86 St (![R](/src/mta_od_data/bullets/R.svg)) | 19,774 | 24,050 | 10,211 | 9,563 | 0 | 0 | 9,192 | 5:00 PM | 1,887 | 849 | 23.3 | 2.22 | 7:28 AM | 265 | 0.31 |
| Prospect Park (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![S](/src/mta_od_data/bullets/S.svg)), NB & SB | 19,715 | 26,355 | 11,267 | 8,448 | 10,208 | 6,688 | 71,210 | 8:00 AM | 2,380 | 1,022 | 19.3 | 2.33 | 8:08 AM | 173 | 0.17 |
| 23 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown | 19,454 | 27,398 | 8,578 | 10,876 | 24 | 24 | 59,468 | 5:00 PM | 1,920 | 671 | 29.0 | 2.86 | 8:33 AM | 119 | 0.18 |
| 23 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown | 19,230 | 27,082 | 10,602 | 8,627 | 24 | 24 | 63,503 | 8:00 AM | 1,853 | 671 | 28.7 | 2.76 | 6:10 PM | 134 | 0.20 |
| World Trade Center (![E](/src/mta_od_data/bullets/E.svg)) | 19,137 | 27,944 | 9,806 | 9,331 | 4,796 | 4,796 | 0 | 5:00 PM | 2,124 | 812 | 23.6 | 2.62 | 8:30 AM | 189 | 0.23 |
| Canal St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown | 18,990 | 28,044 | 6,322 | 12,668 | 2,247 | 1,156 | 85,480 | 5:00 PM | 2,055 | 1,271 | 14.9 | 1.62 | 9:24 AM | 164 | 0.13 |
| 103 St-Corona Plaza (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 18,848 | 20,714 | 17,079 | 1,769 | 0 | 0 | 59,665 | 7:00 AM | 2,778 | 640 | 29.4 | 4.34 | 5:14 AM | 260 | 0.41 |
| 149 St-Hostos (![4](/src/mta_od_data/bullets/4.svg)), NB | 18,622 | 27,640 | 11,418 | 7,203 | 13,489 | 13,489 | 52,362 | 4:00 PM | 1,996 | 829 | 22.5 | 2.41 | 4:41 PM | 254 | 0.31 |
| Delancey St-Essex St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Inbound | 18,618 | 22,304 | 8,273 | 10,345 | 6,472 | 6,472 | 44,028 | 8:00 AM | 2,413 | 907 | 20.5 | 2.66 | 9:38 AM | 208 | 0.23 |
| 4 Av-9 St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), NB | 18,615 | 22,461 | 13,025 | 5,590 | 12,600 | 12,600 | 34,828 | 8:00 AM | 2,134 | 1,053 | 17.7 | 2.03 | 9:04 AM | 148 | 0.14 |
| 4 Av-9 St (![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 18,538 | 22,477 | 8,539 | 9,999 | 13,212 | 13,212 | 35,112 | 7:00 AM | 2,012 | 652 | 28.4 | 3.09 | 7:54 AM | 193 | 0.30 |
| Borough Hall (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 18,533 | 27,715 | 9,763 | 8,770 | 3,210 | 3,210 | 52,769 | 8:00 AM | 2,924 | 780 | 23.8 | 3.75 | 8:24 AM | 277 | 0.36 |
| 61 St-Woodside (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 18,210 | 22,872 | 12,312 | 5,898 | 2,485 | 2,485 | 79,749 | 8:00 AM | 2,274 | 761 | 23.9 | 2.99 | 8:56 AM | 120 | 0.16 |
| 66 St-Lincoln Center (![1](/src/mta_od_data/bullets/1.svg)) | 18,145 | 25,731 | 12,546 | 5,599 | 3 | 3 | 66,313 | 3:00 PM | 1,910 | 822 | 22.1 | 2.32 | 3:11 PM | 141 | 0.17 |
| 61 St-Woodside (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 18,137 | 22,750 | 6,003 | 12,135 | 2,485 | 2,485 | 83,264 | 5:00 PM | 1,853 | 810 | 22.4 | 2.29 | 3:56 PM | 107 | 0.13 |
| 50 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown ![E](/src/mta_od_data/bullets/E.svg) | 18,126 | 21,618 | 6,499 | 11,626 | 5,334 | 5,334 | 49,742 | 8:00 AM | 1,788 | 830 | 21.9 | 2.16 | 6:06 AM | 323 | 0.39 |
| E 180 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 18,108 | 25,669 | 11,351 | 6,757 | 11,274 | 6,011 | 32,265 | 7:00 AM | 3,493 | 798 | 22.7 | 4.38 | 8:43 AM | 361 | 0.45 |
| Coney Island-Stillwell Av (![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), ![Q](/src/mta_od_data/bullets/Q.svg) | 17,968 | 21,772 | 8,981 | 8,987 | 6,837 | 6,837 | 0 | 8:00 AM | 1,515 | 1,249 | 14.4 | 1.21 | 3:46 PM | 220 | 0.18 |
| 23 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 17,873 | 27,405 | 10,401 | 7,472 | 0 | 0 | 35,339 | 5:00 PM | 2,090 | 676 | 26.4 | 3.09 | 9:24 AM | 133 | 0.20 |
| Utica Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 17,847 | 24,810 | 13,395 | 4,452 | 4,888 | 2,865 | 62,028 | 8:00 AM | 2,980 | 1,212 | 14.7 | 2.46 | 7:53 AM | 178 | 0.15 |
| 175 St (![A](/src/mta_od_data/bullets/A.svg)) | 17,598 | 29,294 | 8,933 | 8,665 | 0 | 0 | 46,681 | 5:00 PM | 1,678 | 820 | 21.4 | 2.04 | 5:41 PM | 190 | 0.23 |
| 28 St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 17,548 | 21,659 | 7,161 | 10,387 | 0 | 0 | 68,994 | 8:00 AM | 1,914 | 514 | 34.1 | 3.72 | 9:00 AM | 149 | 0.29 |
| 28 St (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 17,485 | 21,589 | 10,408 | 7,077 | 0 | 0 | 62,103 | 5:00 PM | 1,957 | 515 | 34.0 | 3.80 | 8:43 AM | 85 | 0.17 |
| 168 St-Washington Hts (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 17,423 | 22,800 | 8,249 | 9,174 | 10,895 | 10,895 | 29,032 | 7:00 AM | 1,600 | 868 | 20.1 | 1.84 | 9:04 AM | 226 | 0.26 |
| 90 St-Elmhurst Av (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 17,286 | 18,625 | 13,977 | 3,309 | 6 | 6 | 87,506 | 7:00 AM | 2,197 | 663 | 26.1 | 3.32 | 7:23 AM | 165 | 0.25 |
| 66 St-Lincoln Center (![1](/src/mta_od_data/bullets/1.svg)), Uptown, platform unknown | 17,273 | 24,477 | 4,952 | 12,321 | 3 | 3 | 69,964 | 8:00 AM | 1,658 | | | | 7:42 AM | 199 | |
| 5 Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Downtown | 16,768 | 30,563 | 10,849 | 5,919 | 144 | 144 | 100,382 | 5:00 PM | 2,953 | 680 | 24.6 | 4.34 | 5:25 PM | 205 | 0.30 |
| Vernon Blvd-Jackson Av (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 16,768 | 18,015 | 12,605 | 4,162 | 8 | 8 | 76,657 | 8:00 AM | 3,049 | 534 | 31.4 | 5.71 | 8:57 AM | 98 | 0.18 |
| 103 St-Corona Plaza (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 16,638 | 18,387 | 1,289 | 15,348 | 0 | 0 | 45,396 | 5:00 PM | 2,279 | 630 | 26.4 | 3.61 | 4:44 PM | 276 | 0.44 |
| 23 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 16,499 | 25,283 | 6,346 | 10,153 | 0 | 0 | 39,100 | 5:00 PM | 1,599 | 675 | 24.5 | 2.37 | 8:41 AM | 162 | 0.24 |
| 145 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 16,448 | 22,773 | 6,684 | 9,764 | 6,790 | 6,056 | 44,540 | 5:00 PM | 1,967 | 1,487 | 11.1 | 1.32 | 5:53 PM | 248 | 0.17 |
| Woodhaven Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 16,373 | 22,610 | 13,629 | 2,744 | 0 | 0 | 20,852 | 7:00 AM | 2,121 | 688 | 23.8 | 3.09 | 8:36 AM | 180 | 0.26 |
| Grand Av-Newtown (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 16,335 | 20,067 | 14,137 | 2,198 | 0 | 0 | 32,283 | 7:00 AM | 2,616 | 684 | 23.9 | 3.83 | 8:38 AM | 226 | 0.33 |
| Vernon Blvd-Jackson Av (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 16,227 | 17,460 | 3,794 | 12,432 | 8 | 8 | 85,239 | 5:00 PM | 2,375 | 504 | 32.2 | 4.71 | 5:37 PM | 143 | 0.28 |
| Grand Av-Newtown (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 16,204 | 19,913 | 2,128 | 14,076 | 0 | 0 | 36,134 | 6:00 PM | 2,036 | 689 | 23.5 | 2.95 | 6:02 PM | 244 | 0.35 |
| 168 St-Washington Hts (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 16,183 | 20,927 | 7,038 | 9,145 | 9,541 | 9,541 | 29,114 | 4:00 PM | 1,566 | 603 | 26.8 | 2.60 | 5:22 PM | 131 | 0.22 |
| 8 St-NYU (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 16,181 | 20,733 | 3,326 | 12,855 | 19 | 19 | 28,552 | 5:00 PM | 1,487 | 563 | 28.7 | 2.64 | 5:29 PM | 196 | 0.35 |
| 90 St-Elmhurst Av (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 16,179 | 17,435 | 2,721 | 13,459 | 6 | 6 | 69,125 | 5:00 PM | 1,842 | 610 | 26.5 | 3.02 | 3:54 PM | 216 | 0.35 |
| Woodhaven Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 16,130 | 22,272 | 2,599 | 13,531 | 0 | 0 | 24,732 | 5:00 PM | 1,991 | 679 | 23.8 | 2.93 | 6:04 PM | 220 | 0.32 |
| 50 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown ![E](/src/mta_od_data/bullets/E.svg) | 16,036 | 18,854 | 9,527 | 6,509 | 3,233 | 3,233 | 57,993 | 4:00 PM | 1,711 | 827 | 19.4 | 2.07 | 6:04 PM | 219 | 0.27 |
| Flatbush Av-Brooklyn College (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 16,030 | 22,181 | 16,030 | 0 | 0 | 0 | 0 | 8:00 AM | 2,241 | 528 | 30.4 | 4.24 | 7:59 AM | 224 | 0.42 |
| Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 15,925 | 23,666 | 7,784 | 8,141 | 3,497 | 2,834 | 11,322 | 8:00 AM | 2,019 | 835 | 19.1 | 2.42 | 9:02 AM | 293 | 0.35 |
| 3 Av-149 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 15,914 | 24,078 | 3,559 | 12,355 | 91 | 91 | 56,069 | 5:00 PM | 1,691 | 560 | 28.4 | 3.02 | 5:02 PM | 144 | 0.26 |
| 4 Av-9 St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), SB | 15,858 | 19,187 | 4,806 | 11,051 | 9,575 | 9,575 | 34,014 | 5:00 PM | 1,683 | 1,190 | 13.3 | 1.41 | 6:05 PM | 152 | 0.13 |
| WTC Cortlandt (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 15,836 | 15,876 | 14,232 | 1,603 | 0 | 0 | 17,934 | 5:00 PM | 2,444 | 528 | 30.0 | 4.63 | 5:21 PM | 124 | 0.24 |
| Brighton Beach (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 15,816 | 21,113 | 11,356 | 4,461 | 6,154 | 3,077 | 8,475 | 7:00 AM | 1,827 | 857 | 18.5 | 2.13 | 7:44 AM | 199 | 0.23 |
| 2 Av (![F](/src/mta_od_data/bullets/F.svg)), Downtown | 15,807 | 20,051 | 4,324 | 11,483 | 0 | 0 | 66,114 | 6:00 PM | 1,625 | 1,001 | 15.8 | 1.62 | 5:47 PM | 160 | 0.16 |
| 145 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Uptown | 15,771 | 22,168 | 8,036 | 7,734 | 6,148 | 5,614 | 39,013 | 4:00 PM | 2,046 | 2,392 | 6.6 | 0.86 | 5:53 PM | 275 | 0.11 |
| 96 St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 15,740 | 19,571 | 12,180 | 3,560 | 27 | 27 | 44,254 | 8:00 AM | 1,855 | 519 | 30.3 | 3.57 | 5:56 PM | 117 | 0.22 |
| Utica Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Outbound | 15,724 | 21,953 | 3,474 | 12,250 | 2,882 | 1,862 | 60,319 | 5:00 PM | 2,025 | 1,045 | 15.0 | 1.94 | 6:58 PM | 241 | 0.23 |
| 116 St-Columbia University (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 15,631 | 19,927 | 12,885 | 2,745 | 0 | 0 | 53,881 | 5:00 PM | 1,975 | 1,078 | 14.5 | 1.83 | 5:59 PM | 112 | 0.10 |
| Jamaica-179 St (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 15,543 | 23,319 | 15,543 | 0 | 6 | 6 | 0 | 7:00 AM | 2,606 | 861 | 18.1 | 3.03 | 5:15 AM | 233 | 0.27 |
| Canal St (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 15,485 | 20,634 | 13,803 | 1,682 | 6,886 | 6,886 | 8,191 | 5:00 PM | 1,592 | 529 | 29.3 | 3.01 | 6:20 PM | 104 | 0.20 |
| 96 St (![6](/src/mta_od_data/bullets/6.svg)), The Bronx | 15,470 | 19,232 | 3,505 | 11,965 | 27 | 27 | 47,745 | 8:00 AM | 1,724 | 515 | 30.1 | 3.35 | 7:21 AM | 171 | 0.33 |
| 8 St-NYU (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 15,440 | 19,868 | 12,106 | 3,334 | 19 | 19 | 24,109 | 5:00 PM | 1,693 | 568 | 27.2 | 2.98 | 6:58 PM | 144 | 0.25 |
| 116 St-Columbia University (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 15,379 | 19,607 | 2,508 | 12,871 | 0 | 0 | 55,035 | 9:00 AM | 1,616 | 1,169 | 13.2 | 1.38 | 8:55 AM | 166 | 0.14 |
| Myrtle Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Outbound | 15,357 | 20,111 | 5,809 | 9,548 | 5,339 | 3,317 | 35,359 | 5:00 PM | 1,920 | 726 | 21.2 | 2.64 | 5:42 PM | 223 | 0.31 |
| Spring St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown | 15,348 | 18,180 | 4,287 | 11,061 | 0 | 0 | 41,198 | 9:00 AM | 1,671 | 836 | 18.4 | 2.00 | 9:22 AM | 140 | 0.17 |
| 86 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 15,282 | 20,031 | 10,875 | 4,407 | 17 | 17 | 54,227 | 8:00 AM | 2,025 | 937 | 16.3 | 2.16 | 8:05 AM | 87 | 0.09 |
| 2 Av (![F](/src/mta_od_data/bullets/F.svg)), Uptown | 15,233 | 19,358 | 10,746 | 4,487 | 0 | 0 | 63,776 | 8:00 AM | 1,507 | 905 | 16.8 | 1.67 | 8:40 AM | 120 | 0.13 |
| Wall St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Uptown | 15,199 | 23,000 | 13,050 | 2,149 | 0 | 0 | 70,885 | 5:00 PM | 2,121 | 615 | 24.7 | 3.45 | 6:46 PM | 156 | 0.25 |
| Bergen St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), SB | 15,191 | 18,088 | 3,268 | 11,923 | 4,375 | 3,258 | 52,185 | 5:00 PM | 1,631 | 405 | 37.5 | 4.03 | 5:51 PM | 146 | 0.36 |
| Flatbush Av-Brooklyn College (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | 15,160 | 20,986 | 0 | 15,160 | 0 | 0 | 0 | 6:00 PM | 1,721 | 507 | 29.9 | 3.39 | 6:13 PM | 205 | 0.40 |
| 86 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 15,091 | 19,751 | 4,273 | 10,817 | 17 | 17 | 60,810 | 5:00 PM | 1,522 | 911 | 16.6 | 1.67 | 5:22 PM | 106 | 0.12 |
| WTC Cortlandt (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 15,053 | 15,165 | 1,270 | 13,783 | 0 | 0 | 16,889 | 8:00 AM | 1,990 | 529 | 28.5 | 3.76 | 8:37 AM | 160 | 0.30 |
| Astor Pl (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 14,903 | 20,277 | 11,228 | 3,675 | 0 | 0 | 48,051 | 8:00 AM | 1,417 | 620 | 24.0 | 2.28 | 10:54 PM | 61 | 0.10 |
| Spring St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown | 14,903 | 17,655 | 10,344 | 4,560 | 0 | 0 | 40,306 | 5:00 PM | 1,877 | 837 | 17.8 | 2.24 | 9:20 AM | 118 | 0.14 |
| Wall St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Downtown | 14,894 | 22,558 | 1,835 | 13,059 | 0 | 0 | 58,834 | 8:00 AM | 1,897 | 616 | 24.2 | 3.08 | 5:51 PM | 140 | 0.23 |
| Borough Hall (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Outbound | 14,770 | 22,336 | 6,002 | 8,768 | 1,578 | 1,578 | 41,050 | 5:00 PM | 1,580 | 618 | 23.9 | 2.56 | 5:59 PM | 102 | 0.16 |
| Jamaica-179 St (![F](/src/mta_od_data/bullets/F.svg)) | 14,698 | 22,062 | 0 | 14,698 | 6 | 6 | 0 | 5:00 PM | 2,255 | 880 | 16.7 | 2.56 | 5:59 PM | 229 | 0.26 |
| Canal St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Downtown, platform unknown | 14,483 | 19,505 | 3,858 | 10,625 | 8,882 | 8,882 | 15,974 | 8:00 AM | 1,551 | | | | 9:10 AM | 201 | |
| Inwood-207 St (![A](/src/mta_od_data/bullets/A.svg)) | 14,351 | 21,146 | 7,299 | 7,052 | 0 | 0 | 0 | 8:00 AM | 1,319 | 1,152 | 12.5 | 1.14 | 7:43 AM | 165 | 0.14 |
| 46 St-Bliss St (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 14,144 | 16,184 | 9,437 | 4,706 | 749 | 749 | 87,354 | 8:00 AM | 1,873 | 492 | 28.7 | 3.81 | 8:58 AM | 82 | 0.17 |
| 5 Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 14,111 | 18,569 | 6,906 | 7,205 | 305 | 305 | 60,600 | 5:00 PM | 1,479 | 847 | 16.7 | 1.75 | 9:05 AM | 82 | 0.10 |
| 4 Av-9 St (![R](/src/mta_od_data/bullets/R.svg)), SB | 14,095 | 17,141 | 7,017 | 7,078 | 8,865 | 8,865 | 33,677 | 4:00 PM | 1,452 | 589 | 23.9 | 2.46 | 3:59 PM | 139 | 0.24 |
| Court St (![R](/src/mta_od_data/bullets/R.svg)) | 14,089 | 20,610 | 6,336 | 7,752 | 5,051 | 5,051 | 33,130 | 5:00 PM | 1,453 | 1,008 | 14.0 | 1.44 | 5:43 PM | 113 | 0.11 |
| 46 St-Bliss St (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 14,040 | 16,069 | 4,591 | 9,450 | 749 | 749 | 90,701 | 5:00 PM | 1,643 | 497 | 28.3 | 3.31 | 5:47 PM | 87 | 0.18 |
| Nevins St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 13,892 | 18,888 | 7,756 | 6,136 | 5,266 | 2,775 | 97,595 | 8:00 AM | 2,518 | 818 | 17.0 | 3.08 | 8:42 AM | 150 | 0.18 |
| Houston St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 13,878 | 18,019 | 2,522 | 11,356 | 10 | 10 | 27,584 | 8:00 AM | 2,114 | 530 | 26.2 | 3.99 | 8:29 AM | 186 | 0.35 |
| 82 St-Jackson Hts (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 13,871 | 17,799 | 3,616 | 10,256 | 20 | 20 | 78,969 | 4:00 PM | 1,457 | 634 | 21.9 | 2.30 | 3:52 PM | 146 | 0.23 |
| Astor Pl (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 13,684 | 18,503 | 2,815 | 10,870 | 0 | 0 | 42,887 | 6:00 PM | 1,334 | 621 | 22.0 | 2.15 | 6:18 PM | 120 | 0.19 |
| 111 St (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 13,636 | 14,014 | 10,907 | 2,728 | 0 | 0 | 50,527 | 7:00 AM | 1,983 | 544 | 25.1 | 3.64 | 5:12 AM | 162 | 0.30 |
| Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 13,617 | 20,378 | 6,535 | 7,082 | 1,485 | 1,464 | 12,026 | 5:00 PM | 1,777 | 836 | 16.3 | 2.13 | 4:42 PM | 157 | 0.19 |
| E 180 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 13,451 | 18,329 | 4,586 | 8,865 | 6,786 | 3,767 | 32,324 | 6:00 PM | 1,905 | 780 | 17.3 | 2.44 | 4:40 PM | 436 | 0.56 |
| 5 Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Queens | 13,417 | 17,658 | 6,469 | 6,948 | 305 | 305 | 48,147 | 5:00 PM | 1,345 | 849 | 15.8 | 1.59 | 9:42 AM | 89 | 0.11 |
| Houston St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 13,407 | 17,273 | 10,740 | 2,668 | 10 | 10 | 26,266 | 5:00 PM | 2,044 | 529 | 25.3 | 3.86 | 5:35 PM | 131 | 0.25 |
| 50 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Downtown ![C](/src/mta_od_data/bullets/C.svg) | 13,331 | 16,235 | 7,314 | 6,018 | 5,636 | 5,636 | 21,286 | 6:00 PM | 1,221 | 830 | 16.1 | 1.47 | 4:16 PM | 237 | 0.29 |
| Grand Army Plaza (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 13,270 | 17,399 | 6,543 | 6,727 | 125 | 63 | 69,427 | 8:00 AM | 1,461 | 1,383 | 9.6 | 1.06 | 6:01 PM | 103 | 0.07 |
| Parkchester (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 13,200 | 21,159 | 11,965 | 1,235 | 1,952 | 1,454 | 17,427 | 7:00 AM | 2,409 | 783 | 16.9 | 3.08 | 8:56 AM | 303 | 0.39 |
| 82 St-Jackson Hts (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 13,149 | 16,924 | 9,849 | 3,300 | 20 | 20 | 98,183 | 8:00 AM | 1,268 | 647 | 20.3 | 1.96 | 8:49 AM | 91 | 0.14 |
| Church Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 13,006 | 21,280 | 10,852 | 2,155 | 1,020 | 599 | 60,355 | 8:00 AM | 1,943 | 1,053 | 12.3 | 1.84 | 8:54 AM | 186 | 0.18 |
| Bergen St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), NB | 12,840 | 15,152 | 10,793 | 2,047 | 2,142 | 2,142 | 56,416 | 8:00 AM | 1,688 | 406 | 31.6 | 4.16 | 8:29 AM | 135 | 0.33 |
| 111 St (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 12,727 | 13,076 | 2,354 | 10,374 | 0 | 0 | 36,312 | 5:00 PM | 1,422 | 544 | 23.4 | 2.61 | 5:16 PM | 194 | 0.36 |
| Parkchester (![6](/src/mta_od_data/bullets/6.svg)), NB | 12,687 | 20,330 | 1,215 | 11,473 | 1,947 | 1,452 | 16,543 | 4:00 PM | 1,641 | 810 | 15.7 | 2.03 | 5:15 PM | 221 | 0.27 |
| 79 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 12,646 | 16,001 | 9,441 | 3,205 | 19 | 19 | 61,896 | 8:00 AM | 1,406 | 818 | 15.5 | 1.72 | 8:06 AM | 65 | 0.08 |
| Newkirk Plaza (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), SB | 12,607 | 16,920 | 3,291 | 9,315 | 4,070 | 2,240 | 45,473 | 6:00 PM | 1,529 | 694 | 18.2 | 2.20 | 4:04 PM | 219 | 0.32 |
| Church Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), SB | 12,595 | 20,817 | 2,043 | 10,552 | 502 | 341 | 58,438 | 6:00 PM | 1,600 | 932 | 13.5 | 1.72 | 6:05 PM | 192 | 0.21 |
| 79 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 12,544 | 15,854 | 3,149 | 9,395 | 19 | 19 | 68,478 | 5:00 PM | 1,286 | 879 | 14.3 | 1.46 | 7:45 AM | 93 | 0.11 |
| Mets-Willets Point (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 12,530 | 9,986 | 11,412 | 1,118 | 1,145 | 801 | 41,843 | 10:00 PM | 1,802 | 1,407 | 8.9 | 1.28 | 11:01 PM | 272 | 0.19 |
| Canal St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 12,443 | 16,615 | 1,543 | 10,901 | 4,220 | 4,203 | 4,946 | 5:00 PM | 1,122 | 580 | 21.5 | 1.93 | 9:53 PM | 109 | 0.19 |
| 110 St-Malcolm X Plaza (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 12,264 | 18,842 | 6,059 | 6,205 | 42 | 21 | 101,939 | 8:00 AM | 1,214 | 906 | 13.5 | 1.34 | 6:27 PM | 81 | 0.09 |
| Fulton St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Downtown | 12,246 | 17,085 | 1,267 | 10,979 | 6,553 | 6,553 | 4,495 | 8:00 AM | 1,482 | 847 | 14.5 | 1.75 | 9:12 AM | 228 | 0.27 |
| 63 Dr-Rego Park (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 12,211 | 17,483 | 9,580 | 2,631 | 0 | 0 | 14,016 | 8:00 AM | 1,738 | 684 | 17.9 | 2.54 | 8:54 AM | 141 | 0.21 |
| Marcy Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Manhattan | 12,098 | 17,401 | 8,034 | 4,064 | 1,127 | 629 | 46,339 | 8:00 AM | 2,012 | 488 | 24.8 | 4.12 | 8:58 AM | 134 | 0.27 |
| 30 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Manhattan | 12,050 | 19,571 | 11,648 | 402 | 0 | 0 | 21,916 | 8:00 AM | 2,109 | 632 | 19.1 | 3.34 | 8:52 AM | 211 | 0.33 |
| Canal St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 11,944 | 16,151 | 9,421 | 2,523 | 6,807 | 6,807 | 13,885 | 5:00 PM | 1,477 | 466 | 25.6 | 3.17 | 12:11 AM | 184 | 0.39 |
| Carroll St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), NB | 11,908 | 14,009 | 10,101 | 1,807 | 535 | 535 | 48,362 | 8:00 AM | 1,884 | 770 | 15.5 | 2.45 | 8:33 AM | 151 | 0.20 |
| Myrtle-Wyckoff Avs (![M](/src/mta_od_data/bullets/M.svg)), Inbound | 11,879 | 14,138 | 5,513 | 6,366 | 9,466 | 9,466 | 8,163 | 8:00 AM | 1,396 | 646 | 18.4 | 2.16 | 7:31 AM | 169 | 0.26 |
| Nostrand Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Outbound A | 11,856 | 15,287 | 3,360 | 8,496 | 1,443 | 1,443 | 50,891 | 6:00 PM | 1,976 | 1,348 | 8.8 | 1.47 | 6:56 PM | 236 | 0.18 |
| Cortlandt St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 11,756 | 17,658 | 5,631 | 6,126 | 2,043 | 2,043 | 14,154 | 8:00 AM | 1,377 | 676 | 17.4 | 2.04 | 9:19 AM | 139 | 0.21 |
| 125 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown | 11,714 | 16,225 | 3,777 | 7,937 | 153 | 153 | 39,819 | 5:00 PM | 1,157 | 441 | 26.6 | 2.63 | 6:29 PM | 121 | 0.27 |
| Carroll St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), SB | 11,699 | 13,754 | 1,806 | 9,893 | 535 | 535 | 45,560 | 6:00 PM | 1,428 | 905 | 12.9 | 1.58 | 6:03 PM | 133 | 0.15 |
| 30 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Astoria | 11,689 | 18,987 | 437 | 11,252 | 0 | 0 | 21,380 | 5:00 PM | 1,520 | 591 | 19.8 | 2.57 | 5:36 PM | 175 | 0.30 |
| 116 St (![6](/src/mta_od_data/bullets/6.svg)), The Bronx | 11,683 | 16,221 | 4,644 | 7,039 | 151 | 151 | 37,080 | 3:00 PM | 1,251 | 417 | 28.0 | 3.00 | 3:26 PM | 80 | 0.19 |
| DeKalb Av (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 11,681 | 12,697 | 9,472 | 2,209 | 0 | 0 | 51,257 | 8:00 AM | 1,784 | 545 | 21.4 | 3.28 | 7:06 AM | 87 | 0.16 |
| Newkirk Plaza (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 11,666 | 15,804 | 8,961 | 2,706 | 2,949 | 1,679 | 47,593 | 8:00 AM | 1,929 | 690 | 16.9 | 2.79 | 8:51 AM | 167 | 0.24 |
| 81 St-Museum of Natural History (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 11,634 | 14,536 | 1,828 | 9,806 | 0 | 0 | 39,444 | 6:00 PM | 961 | 682 | 17.1 | 1.41 | 6:01 PM | 113 | 0.17 |
| 28 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 11,608 | 16,612 | 3,099 | 8,509 | 0 | 0 | 49,290 | 8:00 AM | 1,374 | 526 | 22.1 | 2.61 | 9:09 AM | 98 | 0.19 |
| Elmhurst Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 11,599 | 13,388 | 10,012 | 1,587 | 0 | 0 | 44,833 | 7:00 AM | 1,799 | 699 | 16.6 | 2.57 | 8:40 AM | 153 | 0.22 |
| 28 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 11,566 | 15,251 | 4,001 | 7,564 | 0 | 0 | 45,252 | 8:00 AM | 1,023 | 562 | 20.6 | 1.82 | 9:25 AM | 110 | 0.20 |
| Fulton St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Brooklyn | 11,557 | 16,142 | 10,358 | 1,199 | 6,634 | 6,634 | 4,177 | 5:00 PM | 1,358 | 849 | 13.6 | 1.60 | 6:02 PM | 146 | 0.17 |
| Prince St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 11,523 | 14,976 | 7,783 | 3,739 | 10 | 6 | 19,660 | 5:00 PM | 1,352 | 565 | 20.4 | 2.39 | 6:56 PM | 113 | 0.20 |
| 125 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Downtown | 11,521 | 15,934 | 7,773 | 3,748 | 153 | 153 | 42,038 | 8:00 AM | 1,150 | 440 | 26.2 | 2.62 | 5:57 PM | 75 | 0.17 |
| 23 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 11,455 | 16,267 | 7,779 | 3,676 | 0 | 0 | 42,100 | 5:00 PM | 1,221 | 508 | 22.5 | 2.40 | 3:25 PM | 66 | 0.13 |
| Elmhurst Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 11,451 | 13,227 | 1,581 | 9,870 | 0 | 0 | 48,630 | 6:00 PM | 1,362 | | | | 6:00 PM | 156 | |
| Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), SB | 11,422 | 16,005 | 2,066 | 9,356 | 1,162 | 596 | 17,470 | 5:00 PM | 1,638 | 804 | 14.2 | 2.04 | 5:36 PM | 294 | 0.37 |
| Hunts Point Av (![6](/src/mta_od_data/bullets/6.svg)), NB | 11,404 | 16,134 | 3,663 | 7,741 | 3,411 | 1,824 | 35,314 | 5:00 PM | 1,434 | 567 | 20.1 | 2.53 | 6:02 PM | 161 | 0.28 |
| 63 Dr-Rego Park (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 11,337 | 16,248 | 2,302 | 9,036 | 0 | 0 | 18,295 | 5:00 PM | 1,523 | 688 | 16.5 | 2.21 | 5:32 PM | 143 | 0.21 |
| 28 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 11,302 | 16,086 | 8,144 | 3,157 | 0 | 0 | 46,722 | 5:00 PM | 1,359 | 524 | 21.6 | 2.60 | 5:05 PM | 77 | 0.15 |
| 23 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 11,293 | 16,162 | 3,337 | 7,956 | 0 | 0 | 44,434 | 8:00 AM | 1,189 | 504 | 22.4 | 2.36 | 9:10 AM | 81 | 0.16 |
| Clark St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | 11,282 | 12,317 | 5,544 | 5,738 | 0 | 0 | 85,337 | 5:00 PM | 1,078 | 339 | 33.3 | 3.18 | 5:52 PM | 89 | 0.26 |
| 81 St-Museum of Natural History (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 11,278 | 14,121 | 9,435 | 1,843 | 0 | 0 | 39,326 | 5:00 PM | 1,614 | 682 | 16.5 | 2.37 | 5:45 PM | 179 | 0.26 |
| 7 Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), SB | 11,274 | 13,823 | 1,301 | 9,973 | 338 | 181 | 29,845 | 5:00 PM | 1,403 | 1,010 | 11.2 | 1.39 | 5:29 PM | 207 | 0.20 |
| 7 Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), NB | 11,227 | 13,787 | 9,831 | 1,396 | 314 | 169 | 32,110 | 8:00 AM | 1,779 | 1,042 | 10.8 | 1.71 | 7:30 AM | 279 | 0.27 |
| Marcy Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Outbound | 11,195 | 15,931 | 3,660 | 7,535 | 132 | 132 | 43,465 | 5:00 PM | 1,350 | 529 | 21.1 | 2.55 | 6:27 PM | 115 | 0.22 |
| 116 St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 11,110 | 15,387 | 7,017 | 4,093 | 151 | 151 | 32,815 | 8:00 AM | 1,478 | 415 | 26.8 | 3.56 | 7:49 AM | 83 | 0.20 |
| 103 St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 11,097 | 14,796 | 7,447 | 3,649 | 53 | 53 | 40,366 | 8:00 AM | 1,506 | 417 | 26.6 | 3.61 | 8:43 AM | 72 | 0.17 |
| Myrtle-Wyckoff Avs (![M](/src/mta_od_data/bullets/M.svg)), Middle Village | 11,068 | 12,997 | 5,793 | 5,275 | 8,456 | 8,456 | 8,075 | 5:00 PM | 1,256 | 670 | 16.5 | 1.88 | 4:42 PM | 152 | 0.23 |
| Steinway St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 11,037 | 16,927 | 3,681 | 7,356 | 16 | 16 | 39,733 | 5:00 PM | 1,311 | 686 | 16.1 | 1.91 | 6:07 PM | 122 | 0.18 |
| Spring St (![6](/src/mta_od_data/bullets/6.svg)), Uptown | 11,029 | 12,960 | 9,158 | 1,871 | 0 | 0 | 20,123 | 5:00 PM | 1,151 | 591 | 18.6 | 1.95 | 6:41 PM | 58 | 0.10 |
| Prince St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 11,001 | 14,206 | 3,012 | 7,988 | 3 | 3 | 23,890 | 5:00 PM | 1,009 | 563 | 19.5 | 1.79 | 4:33 PM | 97 | 0.17 |
| DeKalb Av (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 10,944 | 11,923 | 1,906 | 9,039 | 0 | 0 | 48,103 | 6:00 PM | 1,324 | 542 | 20.2 | 2.44 | 6:00 PM | 98 | 0.18 |
| Prospect Park (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![S](/src/mta_od_data/bullets/S.svg)), SB | 10,875 | 14,558 | 4,023 | 6,852 | 3,168 | 3,168 | 68,807 | 6:00 PM | 1,256 | 1,062 | 10.2 | 1.18 | 5:28 PM | 115 | 0.11 |
| Nostrand Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Manhattan A | 10,871 | 13,845 | 8,311 | 2,561 | 297 | 297 | 52,025 | 8:00 AM | 2,048 | 1,301 | 8.4 | 1.57 | 8:14 AM | 161 | 0.12 |
| Cathedral Pkwy (110 St) (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 10,864 | 13,205 | 2,003 | 8,861 | 0 | 0 | 65,904 | 5:00 PM | 990 | 1,215 | 8.9 | 0.81 | 6:28 PM | 80 | 0.07 |
| Cathedral Pkwy (110 St) (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 10,854 | 13,190 | 8,926 | 1,928 | 0 | 0 | 64,838 | 8:00 AM | 1,094 | 1,243 | 8.7 | 0.88 | 8:08 AM | 62 | 0.05 |
| Woodlawn (![4](/src/mta_od_data/bullets/4.svg)) | 10,850 | 15,159 | 5,541 | 5,309 | 0 | 0 | 0 | 7:00 AM | 1,035 | 790 | 13.7 | 1.31 | 5:01 PM | 157 | 0.20 |
| Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 10,842 | 15,283 | 9,381 | 1,461 | 36 | 32 | 18,369 | 8:00 AM | 1,663 | 788 | 13.8 | 2.11 | 8:42 AM | 161 | 0.20 |
| 28 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 10,797 | 14,252 | 6,865 | 3,933 | 0 | 0 | 41,807 | 5:00 PM | 1,267 | 563 | 19.2 | 2.25 | 6:25 PM | 96 | 0.17 |
| Cortlandt St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 10,790 | 16,116 | 5,227 | 5,563 | 1,732 | 1,732 | 14,892 | 5:00 PM | 1,283 | 677 | 15.9 | 1.89 | 5:36 PM | 131 | 0.19 |
| Broadway (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Manhattan | 10,751 | 11,299 | 10,259 | 493 | 0 | 0 | 33,072 | 8:00 AM | 1,905 | 600 | 17.9 | 3.18 | 8:54 AM | 188 | 0.31 |
| Spring St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 10,695 | 12,500 | 1,332 | 9,362 | 0 | 0 | 14,515 | 5:00 PM | 894 | 614 | 17.4 | 1.46 | 6:22 PM | 91 | 0.15 |
| 137 St-City College (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 10,686 | 14,838 | 8,601 | 2,085 | 0 | 0 | 42,841 | 8:00 AM | 1,250 | 1,005 | 10.6 | 1.24 | 9:10 AM | 74 | 0.07 |
| 21 St-Queensbridge (![M](/src/mta_od_data/bullets/M.svg)), Manhattan | 10,684 | 13,132 | 7,179 | 3,505 | 22 | 22 | 73,751 | 8:00 AM | 1,368 | 680 | 15.7 | 2.01 | 9:03 AM | 114 | 0.17 |
| Ozone Park-Lefferts Blvd (![A](/src/mta_od_data/bullets/A.svg)) | 10,683 | 16,397 | 5,473 | 5,210 | 0 | 0 | 0 | 7:00 AM | 1,106 | 1,110 | 9.6 | 1.00 | 6:22 AM | 242 | 0.22 |
| Christopher St-Stonewall (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 10,629 | 11,519 | 1,978 | 8,651 | 0 | 0 | 36,961 | 6:00 PM | 1,000 | 524 | 20.3 | 1.91 | 5:54 PM | 73 | 0.14 |
| Church Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Flatbush | 10,621 | 14,097 | 1,889 | 8,732 | 2,899 | 1,449 | 21,996 | 5:00 PM | 2,130 | 512 | 20.7 | 4.16 | 6:25 PM | 221 | 0.43 |
| Church Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), NB | 10,612 | 13,697 | 8,412 | 2,200 | 2,682 | 1,359 | 15,938 | 7:00 AM | 1,589 | 490 | 21.6 | 3.24 | 7:47 AM | 171 | 0.35 |
| 137 St-City College (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 10,610 | 14,723 | 2,074 | 8,537 | 0 | 0 | 43,698 | 6:00 PM | 931 | 1,189 | 8.9 | 0.78 | 5:23 PM | 85 | 0.07 |
| 15 St-Prospect Park (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | 10,584 | 14,162 | 5,262 | 5,322 | 5 | 3 | 52,983 | 8:00 AM | 1,134 | 513 | 20.6 | 2.21 | 5:31 PM | 80 | 0.16 |
| Broadway (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Astoria | 10,579 | 11,140 | 514 | 10,065 | 0 | 0 | 32,118 | 5:00 PM | 1,394 | 593 | 17.8 | 2.35 | 5:34 PM | 158 | 0.27 |
| 103 St (![6](/src/mta_od_data/bullets/6.svg)), The Bronx | 10,480 | 13,974 | 3,547 | 6,933 | 53 | 53 | 44,318 | 4:00 PM | 995 | 420 | 24.9 | 2.37 | 3:24 PM | 83 | 0.20 |
| 86 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 10,439 | 12,226 | 2,299 | 8,140 | 0 | 0 | 33,132 | 6:00 PM | 1,051 | 650 | 16.1 | 1.62 | 6:02 PM | 122 | 0.19 |
| Steinway St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 10,434 | 16,008 | 6,985 | 3,449 | 16 | 16 | 34,829 | 8:00 AM | 1,555 | 697 | 15.0 | 2.23 | 8:48 AM | 120 | 0.17 |
| 50 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)), Uptown ![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) | 10,417 | 12,472 | 5,526 | 4,891 | 2,931 | 2,931 | 26,675 | 7:00 AM | 810 | 828 | 12.6 | 0.98 | 7:25 AM | 187 | 0.23 |
| 103 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 10,407 | 13,144 | 8,668 | 1,739 | 0 | 0 | 72,025 | 8:00 AM | 1,348 | 803 | 13.0 | 1.68 | 8:09 AM | 81 | 0.10 |
| 103 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 10,347 | 13,054 | 1,764 | 8,583 | 0 | 0 | 73,002 | 5:00 PM | 1,034 | 771 | 13.4 | 1.34 | 5:17 PM | 90 | 0.12 |
| Fresh Pond Rd (![M](/src/mta_od_data/bullets/M.svg)) | 10,323 | 12,974 | 5,227 | 5,096 | 0 | 0 | 6,503 | 7:00 AM | 1,005 | 1,444 | 7.1 | 0.70 | 7:24 AM | 146 | 0.10 |
| Canal St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 10,303 | 14,400 | 5,008 | 5,296 | 5,245 | 5,223 | 15,700 | 5:00 PM | 1,097 | 643 | 16.0 | 1.71 | 6:01 PM | 100 | 0.16 |
| Christopher St-Stonewall (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 10,267 | 11,052 | 8,225 | 2,041 | 0 | 0 | 34,965 | 5:00 PM | 940 | 524 | 19.6 | 1.79 | 10:59 PM | 62 | 0.12 |
| 135 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Downtown | 10,242 | 16,088 | 7,143 | 3,099 | 833 | 592 | 38,644 | 8:00 AM | 1,376 | 214 | 48.0 | 6.45 | 8:02 AM | 331 | 1.55 |
| 21 St-Queensbridge (![M](/src/mta_od_data/bullets/M.svg)), Outbound | 10,228 | 12,637 | 3,411 | 6,817 | 22 | 22 | 75,913 | 5:00 PM | 1,065 | 689 | 14.9 | 1.55 | 4:27 PM | 86 | 0.13 |
| 8 Av (![N](/src/mta_od_data/bullets/N.svg)), Manhattan | 10,198 | 12,610 | 6,854 | 3,345 | 0 | 0 | 25,846 | 8:00 AM | 1,183 | 760 | 13.4 | 1.56 | 8:28 AM | 104 | 0.14 |
| Euclid Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 10,145 | 14,451 | 8,892 | 1,254 | 2,031 | 1,267 | 35,297 | 7:00 AM | 1,532 | 761 | 13.3 | 2.01 | 7:18 AM | 154 | 0.20 |
| Greenpoint Av (![G](/src/mta_od_data/bullets/G.svg)), SB | 10,095 | 11,293 | 4,932 | 5,163 | 0 | 0 | 27,115 | 5:00 PM | 1,138 | 762 | 13.3 | 1.49 | 5:34 PM | 110 | 0.14 |
| 86 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 10,045 | 11,786 | 7,905 | 2,140 | 0 | 0 | 33,264 | 8:00 AM | 1,227 | 650 | 15.5 | 1.89 | 8:48 AM | 125 | 0.19 |
| Norwood-205 St (![D](/src/mta_od_data/bullets/D.svg)) | 10,003 | 18,432 | 4,988 | 5,014 | 0 | 0 | 0 | 7:00 AM | 991 | 1,118 | 8.9 | 0.89 | 6:14 AM | 143 | 0.13 |
| Greenpoint Av (![G](/src/mta_od_data/bullets/G.svg)), Queens | 9,991 | 11,136 | 4,976 | 5,015 | 0 | 0 | 26,945 | 6:00 PM | 955 | 793 | 12.6 | 1.20 | 6:10 PM | 91 | 0.12 |
| 8 Av (![N](/src/mta_od_data/bullets/N.svg)), Coney Island | 9,977 | 12,404 | 3,408 | 6,569 | 0 | 0 | 25,308 | 5:00 PM | 1,056 | 721 | 13.8 | 1.46 | 5:12 PM | 113 | 0.16 |
| 135 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown | 9,753 | 15,366 | 2,849 | 6,904 | 350 | 350 | 36,692 | 5:00 PM | 962 | 421 | 23.2 | 2.29 | 6:31 PM | 98 | 0.23 |
| 72 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 9,734 | 10,131 | 1,487 | 8,247 | 0 | 0 | 47,764 | 5:00 PM | 923 | 761 | 12.8 | 1.21 | 5:59 PM | 104 | 0.14 |
| Coney Island-Stillwell Av (![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), ![N](/src/mta_od_data/bullets/N.svg) | 9,721 | 10,817 | 4,729 | 4,993 | 3,858 | 3,858 | 0 | 4:00 PM | 964 | 1,592 | 6.1 | 0.61 | 4:55 PM | 146 | 0.09 |
| 33 St-Rawson St (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 9,677 | 12,400 | 4,476 | 5,201 | 10 | 10 | 94,719 | 7:00 AM | 1,324 | 513 | 18.9 | 2.58 | 7:40 AM | 95 | 0.18 |
| 40 St-Lowery St (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 9,662 | 11,832 | 3,203 | 6,459 | 223 | 223 | 96,947 | 5:00 PM | 1,147 | 498 | 19.4 | 2.31 | 5:46 PM | 61 | 0.12 |
| Borough Hall (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 9,660 | 14,353 | 6,774 | 2,886 | 2,550 | 2,550 | 40,120 | 8:00 AM | 1,431 | 767 | 12.6 | 1.87 | 9:01 AM | 182 | 0.24 |
| 40 St-Lowery St (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 9,648 | 11,806 | 6,388 | 3,260 | 223 | 223 | 93,532 | 8:00 AM | 1,596 | 614 | 15.7 | 2.60 | 8:05 AM | 70 | 0.11 |
| 33 St-Rawson St (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 9,629 | 12,350 | 4,998 | 4,631 | 10 | 10 | 98,408 | 3:00 PM | 1,159 | 449 | 21.5 | 2.58 | 3:07 PM | 92 | 0.20 |
| Nassau Av (![G](/src/mta_od_data/bullets/G.svg)), Queens | 9,512 | 11,313 | 4,479 | 5,033 | 0 | 0 | 27,482 | 8:00 AM | 990 | 499 | 19.0 | 1.98 | 6:09 PM | 93 | 0.19 |
| Pelham Bay Park (![6](/src/mta_od_data/bullets/6.svg)) | 9,504 | 15,295 | 4,954 | 4,551 | 0 | 0 | 0 | 7:00 AM | 1,008 | 722 | 13.2 | 1.40 | 8:45 AM | 121 | 0.17 |
| Franklin Av (![S](/src/mta_od_data/bullets/S.svg)) | 9,466 | 12,753 | 4,945 | 4,521 | 7,261 | 7,261 | 0 | 5:00 PM | 832 | 196 | 48.4 | 4.25 | 8:58 AM | 137 | 0.70 |
| Brighton Beach (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), SB | 9,461 | 13,182 | 1,578 | 7,883 | 263 | 132 | 11,652 | 5:00 PM | 952 | 904 | 10.5 | 1.05 | 5:59 PM | 145 | 0.16 |
| Euclid Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Queens | 9,461 | 13,508 | 1,098 | 8,363 | 1,753 | 1,128 | 32,595 | 4:00 PM | 970 | 769 | 12.3 | 1.26 | 6:43 AM | 201 | 0.26 |
| 72 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 9,402 | 9,808 | 7,957 | 1,445 | 0 | 0 | 47,316 | 4:00 PM | 971 | 761 | 12.4 | 1.28 | 5:47 PM | 110 | 0.14 |
| Nassau Av (![G](/src/mta_od_data/bullets/G.svg)), SB | 9,402 | 11,274 | 4,787 | 4,615 | 0 | 0 | 27,432 | 5:00 PM | 1,056 | 498 | 18.9 | 2.12 | 5:57 PM | 99 | 0.20 |
| Astoria Blvd (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Manhattan | 9,382 | 2,655 | 9,222 | 160 | 0 | 0 | 13,096 | 8:00 AM | 1,714 | 1,060 | 8.8 | 1.62 | 8:51 AM | 172 | 0.16 |
| Borough Hall (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Outbound | 9,263 | 13,827 | 3,828 | 5,435 | 1,705 | 1,705 | 36,587 | 5:00 PM | 1,082 | 795 | 11.7 | 1.36 | 5:53 PM | 98 | 0.12 |
| Bay Ridge-95 St (![R](/src/mta_od_data/bullets/R.svg)) | 9,201 | 12,570 | 4,752 | 4,449 | 0 | 0 | 0 | 7:00 AM | 920 | 849 | 10.8 | 1.08 | 5:18 PM | 124 | 0.15 |
| Astoria Blvd (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Astoria | 9,197 | 2,604 | 164 | 9,033 | 0 | 0 | 12,785 | 5:00 PM | 1,247 | 990 | 9.3 | 1.26 | 5:37 PM | 143 | 0.14 |
| 96 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 9,158 | 11,822 | 2,418 | 6,740 | 0 | 0 | 28,691 | 5:00 PM | 942 | 611 | 15.0 | 1.54 | 6:04 PM | 102 | 0.17 |
| City Hall (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | 9,134 | 13,374 | 4,544 | 4,590 | 0 | 0 | 36,907 | 5:00 PM | 989 | 1,541 | 5.9 | 0.64 | 8:51 AM | 87 | 0.06 |
| 110 St (![6](/src/mta_od_data/bullets/6.svg)), Downtown | 9,065 | 11,747 | 6,624 | 2,441 | 3 | 3 | 37,391 | 8:00 AM | 1,254 | 418 | 21.7 | 3.00 | 8:40 AM | 68 | 0.16 |
| Hunts Point Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 9,034 | 12,668 | 6,821 | 2,214 | 1,063 | 650 | 38,651 | 7:00 AM | 1,268 | 638 | 14.2 | 1.99 | 9:04 AM | 195 | 0.30 |
| Van Cortlandt Park-242 St (![1](/src/mta_od_data/bullets/1.svg)) | 9,006 | 14,324 | 4,678 | 4,328 | 0 | 0 | 0 | 7:00 AM | 1,065 | 730 | 12.3 | 1.46 | 7:34 AM | 118 | 0.16 |
| Jefferson St (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 8,894 | 8,405 | 1,585 | 7,310 | 0 | 0 | 55,557 | 6:00 PM | 984 | 540 | 16.5 | 1.82 | 5:59 PM | 74 | 0.14 |
| Jefferson St (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 8,812 | 8,302 | 7,134 | 1,678 | 0 | 0 | 59,051 | 8:00 AM | 939 | 551 | 16.0 | 1.70 | 8:21 AM | 46 | 0.08 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), SB | 8,801 | 11,713 | 1,931 | 6,870 | 0 | 0 | 73,728 | 6:00 PM | 1,192 | 736 | 12.0 | 1.62 | 5:34 PM | 128 | 0.17 |
| Graham Av (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 8,786 | 10,485 | 1,217 | 7,569 | 0 | 0 | 74,609 | 6:00 PM | 1,119 | 559 | 15.7 | 2.00 | 5:53 PM | 89 | 0.16 |
| Church Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 8,749 | 11,546 | 8,023 | 725 | 651 | 326 | 24,738 | 7:00 AM | 1,604 | 516 | 17.0 | 3.11 | 7:52 AM | 262 | 0.51 |
| Graham Av (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 8,728 | 10,413 | 7,547 | 1,181 | 0 | 0 | 77,397 | 8:00 AM | 1,416 | 550 | 15.9 | 2.57 | 8:28 AM | 69 | 0.13 |
| 96 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 8,718 | 11,260 | 6,468 | 2,249 | 0 | 0 | 28,936 | 8:00 AM | 1,052 | 611 | 14.3 | 1.72 | 8:46 AM | 93 | 0.15 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 8,619 | 11,445 | 6,766 | 1,853 | 0 | 0 | 76,849 | 8:00 AM | 1,479 | 678 | 12.7 | 2.18 | 8:59 AM | 130 | 0.19 |
| 53 St (![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 8,583 | 10,566 | 6,530 | 2,053 | 180 | 180 | 24,557 | 7:00 AM | 1,027 | 684 | 12.6 | 1.50 | 7:28 AM | 113 | 0.17 |
| 125 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 8,552 | 9,478 | 6,868 | 1,684 | 0 | 0 | 49,758 | 5:00 PM | 992 | 491 | 17.4 | 2.02 | 5:56 PM | 52 | 0.11 |
| Grant Av (![A](/src/mta_od_data/bullets/A.svg)) | 8,548 | 12,610 | 4,374 | 4,174 | 154 | 77 | 62,499 | 7:00 AM | 837 | 1,230 | 6.9 | 0.68 | 7:40 AM | 95 | 0.08 |
| 125 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 8,547 | 9,458 | 1,619 | 6,928 | 0 | 0 | 50,615 | 5:00 PM | 755 | 455 | 18.8 | 1.66 | 8:40 AM | 84 | 0.18 |
| 110 St (![6](/src/mta_od_data/bullets/6.svg)), The Bronx | 8,538 | 11,071 | 2,396 | 6,142 | 3 | 3 | 41,723 | 5:00 PM | 890 | 416 | 20.5 | 2.14 | 4:45 PM | 59 | 0.14 |
| Roosevelt Island (![M](/src/mta_od_data/bullets/M.svg)), Downtown | 8,460 | 9,128 | 7,220 | 1,240 | 238 | 238 | 79,690 | 8:00 AM | 1,154 | 791 | 10.7 | 1.46 | 8:58 AM | 87 | 0.11 |
| 181 St (![A](/src/mta_od_data/bullets/A.svg)), Downtown | 8,419 | 11,975 | 8,040 | 380 | 0 | 0 | 15,793 | 8:00 AM | 1,303 | 710 | 11.8 | 1.83 | 7:35 AM | 150 | 0.21 |
| Jamaica-Van Wyck (![E](/src/mta_od_data/bullets/E.svg)) | 8,366 | 10,011 | 4,240 | 4,126 | 44 | 22 | 83,450 | 7:00 AM | 862 | 1,261 | 6.6 | 0.68 | 5:57 PM | 76 | 0.06 |
| 181 St (![A](/src/mta_od_data/bullets/A.svg)), Uptown | 8,339 | 11,847 | 324 | 8,015 | 0 | 0 | 15,552 | 6:00 PM | 1,116 | 713 | 11.7 | 1.56 | 6:38 PM | 157 | 0.22 |
| Canal St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 8,338 | 11,391 | 3,459 | 4,879 | 2,767 | 2,754 | 18,254 | 5:00 PM | 859 | 634 | 13.2 | 1.36 | 2:25 PM | 98 | 0.15 |
| Roosevelt Island (![M](/src/mta_od_data/bullets/M.svg)), Queens | 8,244 | 8,928 | 1,164 | 7,080 | 238 | 238 | 81,566 | 5:00 PM | 971 | 789 | 10.4 | 1.23 | 6:06 PM | 86 | 0.11 |
| 157 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 8,169 | 12,800 | 5,973 | 2,196 | 0 | 0 | 35,085 | 8:00 AM | 954 | 934 | 8.7 | 1.02 | 8:57 AM | 70 | 0.08 |
| New Lots Av (![3](/src/mta_od_data/bullets/3.svg)) | 8,149 | 11,147 | 4,386 | 3,763 | 169 | 85 | 0 | 7:00 AM | 868 | 735 | 11.1 | 1.18 | 7:53 AM | 135 | 0.18 |
| 157 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 8,135 | 12,736 | 2,220 | 5,915 | 0 | 0 | 36,040 | 5:00 PM | 813 | 1,044 | 7.8 | 0.78 | 4:06 PM | 64 | 0.06 |
| 116 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Uptown | 8,119 | 11,955 | 2,264 | 5,856 | 65 | 65 | 45,493 | 5:00 PM | 835 | 399 | 20.3 | 2.09 | 6:28 PM | 93 | 0.23 |
| 116 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Downtown | 8,084 | 11,876 | 5,901 | 2,183 | 65 | 65 | 47,629 | 8:00 AM | 993 | 408 | 19.8 | 2.43 | 8:14 AM | 48 | 0.12 |
| Bedford-Nostrand Avs (![G](/src/mta_od_data/bullets/G.svg)), Queens | 8,042 | 10,188 | 4,479 | 3,563 | 0 | 0 | 26,178 | 8:00 AM | 852 | 658 | 12.2 | 1.29 | 8:50 AM | 94 | 0.14 |
| 181 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 7,993 | 11,455 | 6,403 | 1,591 | 0 | 0 | 31,804 | 7:00 AM | 925 | 753 | 10.6 | 1.23 | 9:01 AM | 80 | 0.11 |
| Far Rockaway-Mott Av (![A](/src/mta_od_data/bullets/A.svg)) | 7,951 | 13,733 | 4,339 | 3,612 | 0 | 0 | 0 | 7:00 AM | 742 | 1,471 | 5.4 | 0.50 | 6:37 AM | 163 | 0.11 |
| Fordham Rd (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 7,930 | 11,307 | 7,394 | 536 | 0 | 0 | 21,407 | 7:00 AM | 957 | 585 | 13.5 | 1.63 | 8:55 AM | 66 | 0.11 |
| Forest Av (![M](/src/mta_od_data/bullets/M.svg)) | 7,914 | 9,322 | 4,036 | 3,879 | 0 | 0 | 16,204 | 5:00 PM | 734 | 974 | 8.1 | 0.75 | 5:14 PM | 115 | 0.12 |
| 181 St (![1](/src/mta_od_data/bullets/1.svg)), The Bronx | 7,872 | 11,300 | 1,837 | 6,035 | 0 | 0 | 30,117 | 5:00 PM | 818 | 794 | 9.9 | 1.03 | 4:10 PM | 77 | 0.10 |
| Flushing Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)), Manhattan | 7,797 | 9,908 | 4,134 | 3,662 | 298 | 298 | 29,787 | 8:00 AM | 881 | 517 | 15.1 | 1.71 | 8:28 AM | 86 | 0.17 |
| Flushing Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)), Outbound | 7,794 | 9,950 | 3,768 | 4,026 | 298 | 298 | 27,011 | 5:00 PM | 790 | 520 | 15.0 | 1.52 | 5:23 PM | 66 | 0.13 |
| Livonia Av (![L](/src/mta_od_data/bullets/L.svg)), Canarsie | 7,686 | 10,224 | 1,746 | 5,939 | 5,162 | 5,162 | 15,175 | 5:00 PM | 732 | 371 | 20.7 | 1.97 | 6:02 PM | 79 | 0.21 |
| Halsey St (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 7,667 | 8,348 | 6,040 | 1,627 | 0 | 0 | 31,472 | 8:00 AM | 1,009 | 552 | 13.9 | 1.83 | 8:55 AM | 91 | 0.16 |
| Church Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), SB | 7,609 | 10,020 | 836 | 6,773 | 43 | 39 | 15,164 | 5:00 PM | 893 | 507 | 15.0 | 1.76 | 5:33 PM | 114 | 0.22 |
| Fordham Rd (![4](/src/mta_od_data/bullets/4.svg)), NB | 7,589 | 10,852 | 620 | 6,969 | 0 | 0 | 20,518 | 5:00 PM | 827 | 588 | 12.9 | 1.41 | 6:13 PM | 112 | 0.19 |
| 45 St (![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 7,587 | 9,093 | 6,369 | 1,219 | 53 | 53 | 29,868 | 7:00 AM | 1,030 | 685 | 11.1 | 1.50 | 8:53 AM | 111 | 0.16 |
| 167 St (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 7,487 | 9,761 | 6,393 | 1,094 | 0 | 0 | 47,306 | 7:00 AM | 1,017 | 609 | 12.3 | 1.67 | 7:04 AM | 79 | 0.13 |
| 231 St (![1](/src/mta_od_data/bullets/1.svg)), Manhattan | 7,431 | 10,821 | 7,308 | 123 | 0 | 0 | 8,918 | 7:00 AM | 1,123 | 511 | 14.5 | 2.20 | 8:52 AM | 111 | 0.22 |
| Franklin Av (![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 7,412 | 10,308 | 3,550 | 3,861 | 3,648 | 3,648 | 24,661 | 8:00 AM | 870 | 729 | 10.2 | 1.19 | 8:28 AM | 112 | 0.15 |
| Burnside Av (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 7,357 | 11,124 | 6,566 | 791 | 34 | 34 | 31,694 | 7:00 AM | 870 | 991 | 7.4 | 0.88 | 8:58 AM | 69 | 0.07 |
| 3 Av-138 St (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 7,325 | 9,893 | 5,831 | 1,494 | 234 | 137 | 53,284 | 8:00 AM | 1,135 | 374 | 19.6 | 3.03 | 8:51 AM | 112 | 0.30 |
| Fordham Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 7,325 | 13,428 | 7,149 | 175 | 261 | 261 | 14,557 | 7:00 AM | 902 | 1,393 | 5.3 | 0.65 | 7:41 AM | 131 | 0.09 |
| Halsey St (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 7,322 | 7,973 | 1,553 | 5,768 | 0 | 0 | 29,227 | 5:00 PM | 877 | 550 | 13.3 | 1.60 | 4:50 PM | 67 | 0.12 |
| Chambers St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Downtown | 7,307 | 10,285 | 1,475 | 5,832 | 4,011 | 4,011 | 13,999 | 8:00 AM | 1,021 | 660 | 11.1 | 1.55 | 9:11 AM | 168 | 0.25 |
| Briarwood (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 7,286 | 9,249 | 5,421 | 1,865 | 2,774 | 1,547 | 37,658 | 5:00 AM | 886 | 716 | 10.2 | 1.24 | 5:24 AM | 138 | 0.19 |
| 231 St (![1](/src/mta_od_data/bullets/1.svg)), Van Cortlandt | 7,285 | 10,611 | 117 | 7,169 | 0 | 0 | 8,626 | 5:00 PM | 846 | 530 | 13.7 | 1.59 | 4:19 PM | 88 | 0.17 |
| 167 St (![4](/src/mta_od_data/bullets/4.svg)), NB | 7,274 | 9,506 | 1,164 | 6,110 | 94 | 47 | 44,199 | 4:00 PM | 817 | 547 | 13.3 | 1.49 | 6:04 PM | 105 | 0.19 |
| Kingsbridge Rd (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 7,263 | 10,100 | 6,849 | 413 | 0 | 0 | 15,094 | 7:00 AM | 1,056 | 613 | 11.8 | 1.72 | 7:08 AM | 70 | 0.11 |
| Burnside Av (![4](/src/mta_od_data/bullets/4.svg)), NB | 7,229 | 10,901 | 1,054 | 6,175 | 496 | 265 | 29,868 | 4:00 PM | 711 | 932 | 7.8 | 0.76 | 1:11 AM | 164 | 0.18 |
| Union St (![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 7,216 | 8,250 | 5,593 | 1,623 | 2 | 2 | 42,028 | 8:00 AM | 1,082 | 679 | 10.6 | 1.59 | 8:48 AM | 110 | 0.16 |
| Clinton-Washington Avs (![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 7,212 | 8,449 | 5,625 | 1,588 | 0 | 0 | 26,624 | 8:00 AM | 1,331 | 899 | 8.0 | 1.48 | 8:11 AM | 168 | 0.19 |
| Bedford-Nostrand Avs (![G](/src/mta_od_data/bullets/G.svg)), SB | 7,198 | 9,143 | 3,261 | 3,937 | 0 | 0 | 24,850 | 5:00 PM | 690 | 659 | 10.9 | 1.05 | 6:21 PM | 84 | 0.13 |
| Tremont Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 7,196 | 11,710 | 6,540 | 656 | 842 | 619 | 24,000 | 8:00 AM | 1,222 | 1,246 | 5.8 | 0.98 | 8:01 AM | 192 | 0.15 |
| Fulton St (![G](/src/mta_od_data/bullets/G.svg)), Queens | 7,173 | 7,486 | 3,548 | 3,625 | 0 | 0 | 27,049 | 6:00 PM | 626 | 453 | 15.8 | 1.38 | 8:24 AM | 79 | 0.17 |
| 53 St (![R](/src/mta_od_data/bullets/R.svg)), SB | 7,156 | 8,800 | 1,476 | 5,680 | 180 | 180 | 25,312 | 5:00 PM | 741 | 682 | 10.5 | 1.09 | 5:09 PM | 123 | 0.18 |
| 3 Av (![L](/src/mta_od_data/bullets/L.svg)), Brooklyn | 7,155 | 7,455 | 3,749 | 3,406 | 0 | 0 | 112,146 | 5:00 PM | 774 | 559 | 12.8 | 1.38 | 5:24 PM | 42 | 0.08 |
| 145 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 7,139 | 9,753 | 1,661 | 5,478 | 0 | 0 | 40,293 | 5:00 PM | 689 | 890 | 8.0 | 0.77 | 5:25 PM | 64 | 0.07 |
| Fordham Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), NB | 7,088 | 13,013 | 199 | 6,889 | 273 | 267 | 14,174 | 5:00 PM | 843 | 1,141 | 6.2 | 0.74 | 5:03 PM | 144 | 0.13 |
| 145 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 7,086 | 9,699 | 5,478 | 1,609 | 0 | 0 | 39,448 | 8:00 AM | 765 | 723 | 9.8 | 1.06 | 8:59 AM | 67 | 0.09 |
| Livonia Av (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 7,083 | 9,442 | 5,530 | 1,552 | 3,994 | 3,994 | 16,511 | 8:00 AM | 767 | 334 | 21.2 | 2.30 | 8:01 AM | 93 | 0.28 |
| Franklin Av (![C](/src/mta_od_data/bullets/C.svg)), Outbound | 7,072 | 9,758 | 3,529 | 3,543 | 3,613 | 3,613 | 22,577 | 6:00 PM | 671 | 729 | 9.7 | 0.92 | 5:31 PM | 79 | 0.11 |
| Morgan Av (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 6,985 | 7,764 | 5,859 | 1,126 | 0 | 0 | 65,059 | 8:00 AM | 816 | 556 | 12.6 | 1.47 | 8:58 AM | 37 | 0.07 |
| Morgan Av (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 6,979 | 7,760 | 998 | 5,981 | 0 | 0 | 61,869 | 6:00 PM | 787 | 562 | 12.4 | 1.40 | 5:57 PM | 57 | 0.10 |
| 46 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 6,968 | 9,561 | 5,204 | 1,764 | 9 | 9 | 33,074 | 8:00 AM | 1,130 | 694 | 10.0 | 1.63 | 8:46 AM | 98 | 0.14 |
| Cathedral Pkwy (110 St) (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 6,966 | 8,548 | 5,292 | 1,674 | 0 | 0 | 23,577 | 8:00 AM | 882 | 832 | 8.4 | 1.06 | 8:43 AM | 98 | 0.12 |
| 45 St (![R](/src/mta_od_data/bullets/R.svg)), SB | 6,957 | 8,347 | 1,096 | 5,860 | 53 | 53 | 29,895 | 5:00 PM | 769 | 685 | 10.2 | 1.12 | 5:07 PM | 126 | 0.18 |
| 67 Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 6,952 | 9,787 | 4,727 | 2,225 | 0 | 0 | 11,920 | 7:00 AM | 918 | 694 | 10.0 | 1.32 | 8:52 AM | 77 | 0.11 |
| Winthrop St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 6,942 | 7,382 | 6,596 | 347 | 0 | 0 | 32,414 | 8:00 AM | 861 | 514 | 13.5 | 1.67 | 3:58 PM | 91 | 0.18 |
| 3 Av-138 St (![6](/src/mta_od_data/bullets/6.svg)), NB | 6,933 | 9,365 | 1,449 | 5,483 | 40 | 40 | 50,087 | 5:00 PM | 728 | 360 | 19.3 | 2.02 | 4:39 PM | 60 | 0.17 |
| Coney Island-Stillwell Av (![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), ![D](/src/mta_od_data/bullets/D.svg) | 6,933 | 8,737 | 3,402 | 3,531 | 3,756 | 3,756 | 0 | 8:00 AM | 649 | 1,199 | 5.8 | 0.54 | 7:48 AM | 111 | 0.09 |
| 67 Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 6,924 | 9,773 | 2,377 | 4,546 | 0 | 0 | 16,050 | 5:00 PM | 731 | 677 | 10.2 | 1.08 | 5:33 PM | 90 | 0.13 |
| 46 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 6,902 | 9,481 | 1,738 | 5,164 | 9 | 9 | 38,251 | 6:00 PM | 827 | 702 | 9.8 | 1.18 | 5:53 PM | 91 | 0.13 |
| Middle Village-Metropolitan Av (![M](/src/mta_od_data/bullets/M.svg)) | 6,899 | 8,026 | 3,554 | 3,345 | 0 | 0 | 0 | 7:00 AM | 768 | 888 | 7.8 | 0.87 | 7:22 AM | 129 | 0.15 |
| Crescent St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 6,882 | 9,548 | 3,420 | 3,462 | 43 | 22 | 42,348 | 7:00 AM | 599 | 752 | 9.1 | 0.80 | 5:12 PM | 61 | 0.08 |
| Tremont Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), NB | 6,871 | 11,273 | 689 | 6,182 | 903 | 649 | 23,066 | 5:00 PM | 1,225 | 1,246 | 5.5 | 0.98 | 4:33 PM | 176 | 0.14 |
| Kingsbridge Rd (![4](/src/mta_od_data/bullets/4.svg)), NB | 6,870 | 9,566 | 439 | 6,431 | 0 | 0 | 14,706 | 4:00 PM | 692 | 579 | 11.9 | 1.19 | 6:14 PM | 103 | 0.18 |
| Union St (![R](/src/mta_od_data/bullets/R.svg)), SB | 6,863 | 7,857 | 1,530 | 5,333 | 2 | 2 | 39,225 | 6:00 PM | 885 | 676 | 10.2 | 1.31 | 6:21 PM | 103 | 0.15 |
| Rector St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 6,859 | 9,963 | 6,290 | 569 | 0 | 0 | 13,247 | 5:00 PM | 789 | 481 | 14.2 | 1.64 | 3:26 PM | 47 | 0.10 |
| Bay Ridge Av (![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 6,822 | 8,501 | 6,355 | 467 | 0 | 0 | 19,166 | 8:00 AM | 984 | 687 | 9.9 | 1.43 | 8:56 AM | 119 | 0.17 |
| Winthrop St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Flatbush | 6,806 | 7,240 | 381 | 6,425 | 0 | 0 | 30,348 | 6:00 PM | 671 | 517 | 13.2 | 1.30 | 6:13 PM | 74 | 0.14 |
| Hoyt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Outbound | 6,740 | 8,685 | 3,651 | 3,090 | 0 | 0 | 37,325 | 5:00 PM | 787 | 604 | 11.2 | 1.30 | 5:55 PM | 66 | 0.11 |
| Clinton-Washington Avs (![C](/src/mta_od_data/bullets/C.svg)), Outbound | 6,733 | 7,888 | 1,397 | 5,336 | 0 | 0 | 24,723 | 6:00 PM | 859 | 900 | 7.5 | 0.95 | 6:32 PM | 142 | 0.16 |
| Eastchester-Dyre Av (![5](/src/mta_od_data/bullets/5.svg)) | 6,694 | 10,694 | 3,443 | 3,251 | 0 | 0 | 0 | 7:00 AM | 674 | 772 | 8.7 | 0.87 | 7:14 AM | 135 | 0.18 |
| 18 St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 6,691 | 9,863 | 4,365 | 2,326 | 0 | 0 | 41,410 | 5:00 PM | 762 | 524 | 12.8 | 1.45 | 3:24 PM | 39 | 0.07 |
| Coney Island-Stillwell Av (![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), ![F](/src/mta_od_data/bullets/F.svg) | 6,649 | 8,125 | 4,053 | 2,596 | 2,907 | 2,907 | 0 | 7:00 AM | 681 | 1,270 | 5.2 | 0.54 | 7:27 AM | 119 | 0.09 |
| Northern Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 6,621 | 8,107 | 4,455 | 2,166 | 4 | 4 | 30,382 | 8:00 AM | 942 | 687 | 9.6 | 1.37 | 7:07 AM | 80 | 0.12 |
| Cathedral Pkwy (110 St) (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 6,605 | 8,101 | 1,540 | 5,065 | 0 | 0 | 23,727 | 5:00 PM | 696 | 832 | 7.9 | 0.84 | 6:06 PM | 85 | 0.10 |
| 169 St (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 6,601 | 8,792 | 6,509 | 92 | 0 | 0 | 14,359 | 7:00 AM | 804 | 679 | 9.7 | 1.18 | 5:17 AM | 67 | 0.10 |
| Rockaway Blvd (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 6,599 | 9,137 | 5,626 | 973 | 693 | 395 | 22,427 | 7:00 AM | 919 | 731 | 9.0 | 1.26 | 5:08 AM | 167 | 0.23 |
| 18 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 6,559 | 9,772 | 2,104 | 4,454 | 0 | 0 | 43,317 | 8:00 AM | 795 | 525 | 12.5 | 1.51 | 8:21 AM | 58 | 0.11 |
| Bay Ridge Av (![R](/src/mta_od_data/bullets/R.svg)), Bay Ridge | 6,494 | 8,097 | 445 | 6,050 | 0 | 0 | 17,971 | 6:00 PM | 749 | 688 | 9.4 | 1.09 | 5:12 PM | 135 | 0.20 |
| Junius St (![3](/src/mta_od_data/bullets/3.svg)), New Lots | 6,484 | 8,570 | 1,766 | 4,718 | 4,898 | 4,898 | 6,811 | 4:00 PM | 636 | 478 | 13.6 | 1.33 | 7:42 AM | 96 | 0.20 |
| Junius St (![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 6,477 | 8,423 | 4,727 | 1,750 | 4,257 | 4,257 | 8,002 | 7:00 AM | 693 | 547 | 11.8 | 1.27 | 8:38 AM | 72 | 0.13 |
| 191 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 6,455 | 8,603 | 5,224 | 1,231 | 0 | 0 | 28,171 | 7:00 AM | 884 | 667 | 9.7 | 1.33 | 8:59 AM | 68 | 0.10 |
| 52 St (![7](/src/mta_od_data/bullets/7.svg)) | 6,451 | 9,437 | 3,279 | 3,172 | 0 | 0 | 92,119 | 8:00 AM | 637 | 464 | 13.9 | 1.37 | 5:48 PM | 29 | 0.06 |
| Kingston-Throop Avs (![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 6,446 | 8,165 | 4,997 | 1,449 | 0 | 0 | 19,389 | 8:00 AM | 936 | 868 | 7.4 | 1.08 | 8:58 AM | 123 | 0.14 |
| Wakefield-241 St (![2](/src/mta_od_data/bullets/2.svg)) | 6,356 | 9,431 | 3,314 | 3,042 | 0 | 0 | 0 | 7:00 AM | 652 | 685 | 9.3 | 0.95 | 7:17 AM | 111 | 0.16 |
| Rector St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 6,348 | 9,250 | 321 | 6,026 | 0 | 0 | 12,132 | 8:00 AM | 678 | 527 | 12.1 | 1.29 | 6:00 PM | 58 | 0.11 |
| 169 St (![F](/src/mta_od_data/bullets/F.svg)), Jamaica | 6,289 | 8,381 | 101 | 6,188 | 0 | 0 | 14,019 | 5:00 PM | 752 | 666 | 9.4 | 1.13 | 5:16 PM | 75 | 0.11 |
| Gates Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Manhattan | 6,278 | 8,347 | 4,541 | 1,737 | 28 | 28 | 17,411 | 8:00 AM | 893 | 498 | 12.6 | 1.80 | 8:50 AM | 156 | 0.31 |
| 167 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 6,269 | 9,583 | 5,557 | 713 | 0 | 0 | 27,143 | 7:00 AM | 760 | 1,281 | 4.9 | 0.59 | 7:35 AM | 112 | 0.09 |
| Bay Pkwy (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 6,269 | 8,610 | 5,551 | 717 | 8 | 8 | 7,022 | 7:00 AM | 910 | 1,003 | 6.3 | 0.91 | 8:39 AM | 100 | 0.10 |
| Parsons Blvd (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 6,244 | 7,700 | 5,839 | 404 | 289 | 146 | 21,556 | 7:00 AM | 1,027 | 882 | 7.1 | 1.16 | 7:52 AM | 90 | 0.10 |
| Newkirk Av-Little Haiti (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 6,233 | 8,159 | 6,040 | 193 | 0 | 0 | 15,837 | 7:00 AM | 984 | 514 | 12.1 | 1.92 | 8:01 AM | 92 | 0.18 |
| Hoyt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 6,225 | 8,073 | 2,710 | 3,515 | 0 | 0 | 40,296 | 8:00 AM | 704 | 607 | 10.3 | 1.16 | 7:36 AM | 44 | 0.07 |
| Montrose Av (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 6,197 | 7,338 | 5,093 | 1,104 | 0 | 0 | 69,814 | 8:00 AM | 936 | 556 | 11.1 | 1.68 | 8:25 AM | 44 | 0.08 |
| Simpson St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 6,185 | 8,874 | 1,405 | 4,780 | 0 | 0 | 36,621 | 5:00 PM | 631 | 469 | 13.2 | 1.35 | 4:53 PM | 80 | 0.17 |
| Grand St (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 6,181 | 7,323 | 1,164 | 5,018 | 0 | 0 | 70,809 | 5:00 PM | 638 | 560 | 11.0 | 1.14 | 5:54 PM | 46 | 0.08 |
| Montrose Av (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 6,175 | 7,299 | 1,027 | 5,149 | 0 | 0 | 66,824 | 6:00 PM | 727 | 557 | 11.1 | 1.31 | 5:55 PM | 53 | 0.10 |
| 170 St (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 6,154 | 9,007 | 5,094 | 1,059 | 0 | 0 | 43,305 | 7:00 AM | 863 | 580 | 10.6 | 1.49 | 7:08 AM | 57 | 0.10 |
| Chambers St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Brooklyn | 6,141 | 8,660 | 4,007 | 2,135 | 2,886 | 2,886 | 12,401 | 5:00 PM | 687 | 660 | 9.3 | 1.04 | 5:54 PM | 76 | 0.11 |
| Bay Pkwy (![D](/src/mta_od_data/bullets/D.svg)), SB | 6,135 | 8,430 | 699 | 5,436 | 8 | 8 | 7,022 | 6:00 PM | 754 | 989 | 6.2 | 0.76 | 6:37 PM | 133 | 0.13 |
| Simpson St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 6,114 | 8,746 | 4,837 | 1,278 | 0 | 0 | 39,169 | 7:00 AM | 743 | 453 | 13.5 | 1.64 | 7:54 AM | 63 | 0.14 |
| Parsons Blvd (![F](/src/mta_od_data/bullets/F.svg)), Jamaica | 6,104 | 7,603 | 541 | 5,564 | 491 | 247 | 20,244 | 5:00 PM | 709 | 861 | 7.1 | 0.82 | 2:53 PM | 120 | 0.14 |
| Rockaway Blvd (![A](/src/mta_od_data/bullets/A.svg)), Outbound | 6,095 | 8,421 | 705 | 5,390 | 98 | 98 | 20,083 | 5:00 PM | 772 | 721 | 8.5 | 1.07 | 4:41 PM | 97 | 0.13 |
| 167 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), NB | 6,070 | 9,279 | 654 | 5,417 | 0 | 0 | 27,410 | 4:00 PM | 594 | 1,272 | 4.8 | 0.47 | 5:00 PM | 126 | 0.10 |
| Nostrand Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Outbound C | 6,066 | 7,683 | 831 | 5,234 | 1,035 | 1,035 | 20,871 | 3:00 PM | 473 | 1,348 | 4.5 | 0.35 | 4:37 PM | 104 | 0.08 |
| 36 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Manhattan | 6,052 | 7,578 | 5,481 | 572 | 0 | 0 | 42,759 | 8:00 AM | 807 | 590 | 10.3 | 1.37 | 8:56 AM | 79 | 0.13 |
| Northern Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 6,051 | 7,432 | 1,927 | 4,125 | 4 | 4 | 35,864 | 5:00 PM | 723 | 690 | 8.8 | 1.05 | 5:22 PM | 61 | 0.09 |
| Avenue U (![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 5,966 | 8,107 | 5,011 | 955 | 0 | 0 | 14,093 | 7:00 AM | 848 | 501 | 11.9 | 1.69 | 8:50 AM | 99 | 0.20 |
| Grand St (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 5,966 | 7,076 | 4,818 | 1,147 | 0 | 0 | 73,760 | 8:00 AM | 711 | 571 | 10.5 | 1.25 | 8:31 AM | 30 | 0.05 |
| Bay Pkwy (![N](/src/mta_od_data/bullets/N.svg)), Manhattan | 5,953 | 7,300 | 5,210 | 743 | 0 | 0 | 12,402 | 7:00 AM | 861 | 607 | 9.8 | 1.42 | 8:50 AM | 104 | 0.17 |
| 170 St (![4](/src/mta_od_data/bullets/4.svg)), NB | 5,932 | 8,688 | 1,050 | 4,882 | 0 | 0 | 40,073 | 4:00 PM | 657 | 549 | 10.8 | 1.20 | 6:06 PM | 83 | 0.15 |
| 36 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Astoria | 5,926 | 7,450 | 513 | 5,413 | 0 | 0 | 41,670 | 6:00 PM | 639 | 592 | 10.0 | 1.08 | 5:32 PM | 69 | 0.12 |
| Gates Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Outbound | 5,920 | 7,896 | 1,704 | 4,216 | 28 | 28 | 17,193 | 6:00 PM | 730 | 498 | 11.9 | 1.47 | 5:50 PM | 129 | 0.26 |
| Fort Hamilton Pkwy (![N](/src/mta_od_data/bullets/N.svg)), Manhattan | 5,858 | 4,916 | 4,621 | 1,237 | 0 | 0 | 24,570 | 7:00 AM | 892 | 668 | 8.8 | 1.33 | 8:57 AM | 103 | 0.15 |
| Halsey St (![J](/src/mta_od_data/bullets/J.svg)), Manhattan | 5,853 | 7,970 | 3,867 | 1,987 | 40 | 40 | 15,694 | 8:00 AM | 804 | 493 | 11.9 | 1.63 | 8:10 AM | 106 | 0.22 |
| 3 Av (![L](/src/mta_od_data/bullets/L.svg)), West Side | 5,830 | 6,027 | 2,471 | 3,359 | 0 | 0 | 114,496 | 8:00 AM | 561 | 555 | 10.5 | 1.01 | 8:27 AM | 33 | 0.06 |
| Mosholu Pkwy (![4](/src/mta_od_data/bullets/4.svg)), Woodlawn | 5,822 | 9,284 | 65 | 5,757 | 0 | 0 | 5,244 | 4:00 PM | 559 | 836 | 7.0 | 0.67 | 4:59 PM | 119 | 0.14 |
| Mosholu Pkwy (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 5,792 | 9,232 | 5,727 | 65 | 0 | 0 | 5,476 | 7:00 AM | 725 | 831 | 7.0 | 0.87 | 3:47 PM | 88 | 0.11 |
| Clinton-Washington Avs (![G](/src/mta_od_data/bullets/G.svg)), Queens | 5,787 | 6,429 | 2,523 | 3,264 | 0 | 0 | 27,333 | 5:00 PM | 604 | 577 | 10.0 | 1.05 | 6:07 PM | 74 | 0.13 |
| Broad St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 5,762 | 9,183 | 0 | 5,762 | 0 | 0 | 0 | 8:00 AM | 1,030 | 771 | 7.5 | 1.34 | 9:14 AM | 170 | 0.22 |
| Newkirk Av-Little Haiti (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Flatbush | 5,738 | 7,511 | 166 | 5,572 | 0 | 0 | 14,994 | 6:00 PM | 703 | 512 | 11.2 | 1.37 | 6:11 PM | 80 | 0.16 |
| Pelham Pkwy (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 5,698 | 9,260 | 1,098 | 4,600 | 0 | 0 | 18,110 | 5:00 PM | 675 | 632 | 9.0 | 1.07 | 4:46 PM | 95 | 0.15 |
| Bay Pkwy (![N](/src/mta_od_data/bullets/N.svg)), Coney Island | 5,688 | 6,978 | 704 | 4,984 | 0 | 0 | 12,361 | 6:00 PM | 702 | 675 | 8.4 | 1.04 | 4:44 PM | 109 | 0.16 |
| Dyckman St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 5,682 | 7,099 | 4,926 | 755 | 0 | 0 | 24,476 | 7:00 AM | 699 | 578 | 9.8 | 1.21 | 8:58 AM | 68 | 0.12 |
| Fort Hamilton Pkwy (![N](/src/mta_od_data/bullets/N.svg)), Coney Island | 5,670 | 4,771 | 1,253 | 4,417 | 0 | 0 | 24,299 | 6:00 PM | 652 | 1,200 | 4.7 | 0.54 | 4:38 PM | 92 | 0.08 |
| 191 St (![1](/src/mta_od_data/bullets/1.svg)), The Bronx | 5,669 | 7,591 | 988 | 4,681 | 0 | 0 | 27,274 | 5:00 PM | 586 | 857 | 6.6 | 0.68 | 4:11 PM | 54 | 0.06 |
| 116 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 5,585 | 8,055 | 3,663 | 1,923 | 10 | 10 | 21,589 | 8:00 AM | 654 | 836 | 6.7 | 0.78 | 8:42 AM | 66 | 0.08 |
| Avenue U (![Q](/src/mta_od_data/bullets/Q.svg)), SB | 5,565 | 7,575 | 931 | 4,634 | 0 | 0 | 18,596 | 5:00 PM | 670 | 445 | 12.5 | 1.51 | 5:25 PM | 107 | 0.24 |
| Dyckman St (![A](/src/mta_od_data/bullets/A.svg)), Downtown | 5,564 | 7,803 | 5,562 | 2 | 4 | 2 | 7,297 | 8:00 AM | 745 | 817 | 6.8 | 0.91 | 7:30 AM | 95 | 0.12 |
| Nostrand Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)), Manhattan C | 5,562 | 6,976 | 4,849 | 713 | 706 | 706 | 23,674 | 9:00 AM | 540 | 1,301 | 4.3 | 0.41 | 5:45 PM | 140 | 0.11 |
| Kingston-Throop Avs (![C](/src/mta_od_data/bullets/C.svg)), Outbound | 5,553 | 7,046 | 1,084 | 4,469 | 0 | 0 | 17,234 | 5:00 PM | 638 | 925 | 6.0 | 0.69 | 6:36 PM | 113 | 0.12 |
| Franklin St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 5,547 | 6,094 | 1,316 | 4,231 | 2 | 2 | 22,928 | 8:00 AM | 747 | 525 | 10.6 | 1.42 | 8:32 AM | 67 | 0.13 |
| Pelham Pkwy (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 5,544 | 8,947 | 4,574 | 969 | 0 | 0 | 19,663 | 7:00 AM | 730 | 681 | 8.1 | 1.07 | 8:47 AM | 73 | 0.11 |
| 135 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 5,529 | 7,430 | 3,883 | 1,646 | 482 | 417 | 24,239 | 8:00 AM | 612 | 643 | 8.6 | 0.95 | 5:08 PM | 94 | 0.15 |
| Franklin St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 5,504 | 5,993 | 4,071 | 1,432 | 2 | 2 | 22,225 | 5:00 PM | 688 | 524 | 10.5 | 1.31 | 5:04 PM | 36 | 0.07 |
| 174 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 5,502 | 7,959 | 4,366 | 1,136 | 243 | 125 | 33,641 | 7:00 AM | 686 | 490 | 11.2 | 1.40 | 9:05 AM | 135 | 0.28 |
| 79 St (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 5,502 | 6,911 | 4,765 | 736 | 0 | 0 | 19,408 | 7:00 AM | 958 | 646 | 8.5 | 1.48 | 8:43 AM | 99 | 0.15 |
| Bedford Park Blvd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 5,495 | 8,499 | 5,225 | 270 | 415 | 207 | 4,718 | 7:00 AM | 893 | 1,032 | 5.3 | 0.87 | 7:47 AM | 109 | 0.11 |
| Dyckman St (![A](/src/mta_od_data/bullets/A.svg)), Uptown | 5,466 | 7,670 | 12 | 5,453 | 0 | 0 | 7,040 | 5:00 PM | 620 | 801 | 6.8 | 0.77 | 6:42 PM | 93 | 0.12 |
| Cortelyou Rd (![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 5,447 | 7,080 | 4,486 | 961 | 0 | 0 | 23,883 | 8:00 AM | 794 | 572 | 9.5 | 1.39 | 8:29 AM | 88 | 0.15 |
| 116 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 5,407 | 7,786 | 1,911 | 3,496 | 10 | 10 | 21,772 | 5:00 PM | 564 | 836 | 6.5 | 0.67 | 5:47 PM | 63 | 0.08 |
| Prospect Av (![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 5,379 | 6,700 | 4,325 | 1,054 | 22 | 22 | 40,786 | 8:00 AM | 838 | 692 | 7.8 | 1.21 | 8:59 AM | 95 | 0.14 |
| Broad St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Brooklyn | 5,376 | 8,565 | 5,376 | 0 | 0 | 0 | 0 | 5:00 PM | 1,029 | 766 | 7.0 | 1.34 | 6:00 PM | 147 | 0.19 |
| Elder Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 5,374 | 7,443 | 4,811 | 563 | 0 | 0 | 20,146 | 7:00 AM | 789 | 562 | 9.6 | 1.40 | 7:35 AM | 117 | 0.21 |
| Fort Hamilton Pkwy (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), NB | 5,365 | 6,795 | 5,067 | 298 | 0 | 0 | 22,873 | 8:00 AM | 955 | 605 | 8.9 | 1.58 | 8:17 AM | 76 | 0.13 |
| 79 St (![D](/src/mta_od_data/bullets/D.svg)), SB | 5,343 | 6,712 | 732 | 4,611 | 0 | 0 | 19,097 | 5:00 PM | 700 | 641 | 8.3 | 1.09 | 6:33 PM | 125 | 0.20 |
| Morrison Av-Soundview (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 5,338 | 7,592 | 4,573 | 765 | 0 | 0 | 16,136 | 7:00 AM | 907 | 588 | 9.1 | 1.54 | 7:24 AM | 118 | 0.20 |
| 135 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 5,324 | 7,145 | 1,652 | 3,672 | 352 | 352 | 19,805 | 5:00 PM | 479 | 642 | 8.3 | 0.75 | 4:30 PM | 51 | 0.08 |
| Sutter Av-Rutland Rd (![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 5,305 | 7,488 | 4,608 | 697 | 18 | 18 | 17,207 | 7:00 AM | 767 | 485 | 10.9 | 1.58 | 8:02 AM | 124 | 0.26 |
| 69 St (![7](/src/mta_od_data/bullets/7.svg)) | 5,302 | 6,902 | 2,670 | 2,632 | 0 | 0 | 86,634 | 5:00 PM | 461 | 602 | 8.8 | 0.76 | 6:09 AM | 25 | 0.04 |
| Parkside Av (![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 5,292 | 6,066 | 4,622 | 670 | 0 | 0 | 34,951 | 8:00 AM | 774 | 724 | 7.3 | 1.07 | 8:33 AM | 84 | 0.12 |
| Avenue M (![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 5,286 | 6,510 | 3,791 | 1,494 | 0 | 0 | 15,503 | 8:00 AM | 738 | 477 | 11.1 | 1.55 | 8:55 AM | 64 | 0.13 |
| Van Siclen Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 5,232 | 5,963 | 2,712 | 2,520 | 5 | 3 | 47,244 | 7:00 AM | 570 | 768 | 6.8 | 0.74 | 7:39 AM | 79 | 0.10 |
| New Utrecht Av (![N](/src/mta_od_data/bullets/N.svg)), Manhattan | 5,221 | 6,149 | 3,635 | 1,586 | 2,746 | 2,746 | 22,173 | 7:00 AM | 666 | 738 | 7.1 | 0.90 | 7:28 AM | 74 | 0.10 |
| Avenue M (![Q](/src/mta_od_data/bullets/Q.svg)), SB | 5,211 | 6,420 | 1,504 | 3,707 | 0 | 0 | 20,915 | 5:00 PM | 553 | 408 | 12.8 | 1.36 | 7:38 AM | 82 | 0.20 |
| Clinton-Washington Avs (![G](/src/mta_od_data/bullets/G.svg)), SB | 5,202 | 5,804 | 2,938 | 2,264 | 0 | 0 | 26,145 | 8:00 AM | 656 | 577 | 9.0 | 1.14 | 8:23 AM | 46 | 0.08 |
| Prospect Av (![R](/src/mta_od_data/bullets/R.svg)), SB | 5,195 | 6,451 | 1,027 | 4,168 | 22 | 22 | 36,525 | 5:00 PM | 679 | 685 | 7.6 | 0.99 | 6:25 PM | 80 | 0.12 |
| Fort Hamilton Pkwy (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), SB | 5,175 | 6,546 | 207 | 4,968 | 0 | 0 | 20,949 | 5:00 PM | 687 | 664 | 7.8 | 1.04 | 5:33 PM | 68 | 0.10 |
| 18 Av (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 5,173 | 6,825 | 4,668 | 505 | 0 | 0 | 15,476 | 7:00 AM | 886 | 646 | 8.0 | 1.37 | 8:42 AM | 96 | 0.15 |
| Cortelyou Rd (![Q](/src/mta_od_data/bullets/Q.svg)), SB | 5,170 | 6,720 | 902 | 4,268 | 0 | 0 | 27,482 | 6:00 PM | 619 | 560 | 9.2 | 1.10 | 4:56 PM | 84 | 0.15 |
| Lafayette Av (![C](/src/mta_od_data/bullets/C.svg)), Outbound | 5,165 | 6,013 | 1,900 | 3,265 | 0 | 0 | 28,159 | 5:00 PM | 614 | 781 | 6.6 | 0.79 | 5:51 PM | 93 | 0.12 |
| Prospect Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 5,162 | 7,756 | 4,286 | 876 | 0 | 0 | 44,788 | 7:00 AM | 667 | 463 | 11.1 | 1.44 | 7:57 AM | 64 | 0.14 |
| Dyckman St (![1](/src/mta_od_data/bullets/1.svg)), The Bronx | 5,160 | 6,467 | 778 | 4,381 | 0 | 0 | 23,881 | 4:00 PM | 585 | 472 | 10.9 | 1.24 | 4:13 PM | 57 | 0.12 |
| Kosciuszko St (![J](/src/mta_od_data/bullets/J.svg)), Manhattan | 5,157 | 6,281 | 3,956 | 1,201 | 21 | 21 | 20,650 | 8:00 AM | 733 | 496 | 10.4 | 1.48 | 8:13 AM | 98 | 0.20 |
| Classon Av (![G](/src/mta_od_data/bullets/G.svg)), Queens | 5,126 | 6,389 | 2,506 | 2,620 | 0 | 0 | 27,235 | 8:00 AM | 533 | 665 | 7.7 | 0.80 | 5:59 PM | 55 | 0.08 |
| Elder Av (![6](/src/mta_od_data/bullets/6.svg)), NB | 5,107 | 7,061 | 501 | 4,607 | 0 | 0 | 17,123 | 5:00 PM | 628 | 564 | 9.0 | 1.11 | 4:56 PM | 88 | 0.16 |
| Parkside Av (![Q](/src/mta_od_data/bullets/Q.svg)), SB | 5,081 | 5,828 | 621 | 4,460 | 0 | 0 | 39,028 | 6:00 PM | 645 | 577 | 8.8 | 1.12 | 5:59 PM | 82 | 0.14 |
| Prospect Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 5,068 | 7,647 | 943 | 4,125 | 0 | 0 | 41,950 | 4:00 PM | 525 | 465 | 10.9 | 1.13 | 4:50 PM | 67 | 0.15 |
| 9 Av (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 5,066 | 6,035 | 4,335 | 731 | 0 | 0 | 29,313 | 7:00 AM | 722 | 1,160 | 4.4 | 0.62 | 8:29 AM | 103 | 0.09 |
| New Utrecht Av (![N](/src/mta_od_data/bullets/N.svg)), Coney Island | 5,059 | 5,948 | 1,342 | 3,717 | 2,467 | 2,467 | 21,835 | 5:00 PM | 536 | 584 | 8.7 | 0.92 | 6:25 PM | 77 | 0.13 |
| Kings Hwy (![N](/src/mta_od_data/bullets/N.svg)), Manhattan | 5,053 | 4,843 | 4,522 | 531 | 0 | 0 | 8,623 | 7:00 AM | 846 | 521 | 9.7 | 1.62 | 8:48 AM | 102 | 0.19 |
| 207 St (![1](/src/mta_od_data/bullets/1.svg)), The Bronx | 5,026 | 6,747 | 672 | 4,354 | 0 | 0 | 20,305 | 4:00 PM | 492 | 453 | 11.1 | 1.09 | 4:14 PM | 51 | 0.11 |
| Seneca Av (![M](/src/mta_od_data/bullets/M.svg)) | 5,014 | 6,943 | 2,588 | 2,426 | 0 | 0 | 23,638 | 7:00 AM | 463 | 868 | 5.8 | 0.53 | 7:28 AM | 66 | 0.08 |
| 9 Av (![D](/src/mta_od_data/bullets/D.svg)), SB | 5,007 | 5,972 | 747 | 4,260 | 62 | 31 | 28,315 | 5:00 PM | 579 | 1,093 | 4.6 | 0.53 | 6:21 PM | 101 | 0.09 |
| Bedford Park Blvd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), NB | 5,002 | 7,651 | 124 | 4,878 | 104 | 52 | 4,890 | 5:00 PM | 561 | 1,043 | 4.8 | 0.54 | 5:07 PM | 79 | 0.08 |
| 18 Av (![D](/src/mta_od_data/bullets/D.svg)), SB | 4,997 | 6,592 | 461 | 4,536 | 0 | 0 | 15,293 | 5:00 PM | 697 | 691 | 7.2 | 1.01 | 6:34 PM | 125 | 0.18 |
| Canal St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 4,996 | 8,128 | 1,024 | 3,972 | 10 | 10 | 26,135 | 8:00 AM | 645 | 498 | 10.0 | 1.30 | 8:31 AM | 59 | 0.12 |
| Kingsbridge Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 4,992 | 8,801 | 4,891 | 101 | 0 | 0 | 9,842 | 7:00 AM | 855 | 1,148 | 4.3 | 0.74 | 7:49 AM | 104 | 0.09 |
| Canal St (![1](/src/mta_od_data/bullets/1.svg)), Uptown | 4,971 | 8,003 | 3,805 | 1,167 | 10 | 10 | 25,129 | 5:00 PM | 726 | 526 | 9.4 | 1.38 | 5:05 PM | 38 | 0.07 |
| 174 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 4,961 | 7,175 | 1,039 | 3,923 | 7 | 7 | 31,770 | 4:00 PM | 544 | 447 | 11.1 | 1.22 | 4:57 PM | 67 | 0.15 |
| Kosciuszko St (![J](/src/mta_od_data/bullets/J.svg)), Outbound | 4,936 | 6,026 | 1,221 | 3,715 | 21 | 21 | 19,689 | 6:00 PM | 597 | 497 | 9.9 | 1.20 | 6:04 PM | 98 | 0.20 |
| Castle Hill Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 4,927 | 7,197 | 4,557 | 370 | 0 | 0 | 14,104 | 7:00 AM | 855 | 622 | 7.9 | 1.37 | 6:15 AM | 98 | 0.16 |
| Halsey St (![J](/src/mta_od_data/bullets/J.svg)), Outbound | 4,896 | 6,693 | 1,650 | 3,246 | 40 | 40 | 15,559 | 5:00 PM | 569 | 494 | 9.9 | 1.15 | 5:56 PM | 101 | 0.20 |
| Avenue J (![Q](/src/mta_od_data/bullets/Q.svg)), SB | 4,892 | 6,633 | 1,490 | 3,403 | 0 | 0 | 23,132 | 5:00 PM | 559 | 418 | 11.7 | 1.34 | 5:00 PM | 63 | 0.15 |
| West Farms Sq-E Tremont Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 4,865 | 7,910 | 3,769 | 1,096 | 182 | 182 | 31,008 | 7:00 AM | 456 | 544 | 8.9 | 0.84 | 8:53 AM | 47 | 0.09 |
| Sterling St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 4,852 | 6,145 | 4,470 | 382 | 0 | 0 | 38,628 | 8:00 AM | 763 | 512 | 9.5 | 1.49 | 8:08 AM | 73 | 0.14 |
| Kingsbridge Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), NB | 4,837 | 8,543 | 116 | 4,721 | 0 | 0 | 9,651 | 5:00 PM | 603 | 1,149 | 4.2 | 0.52 | 5:05 PM | 84 | 0.07 |
| Avenue J (![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 4,835 | 6,558 | 3,427 | 1,408 | 0 | 0 | 17,886 | 8:00 AM | 615 | 372 | 13.0 | 1.65 | 8:57 AM | 61 | 0.16 |
| 207 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 4,815 | 6,432 | 4,301 | 515 | 0 | 0 | 20,930 | 7:00 AM | 563 | 513 | 9.4 | 1.10 | 8:56 AM | 55 | 0.11 |
| Kings Hwy (![N](/src/mta_od_data/bullets/N.svg)), Coney Island | 4,813 | 4,613 | 517 | 4,296 | 49 | 25 | 8,768 | 6:00 PM | 614 | 544 | 8.8 | 1.13 | 4:46 PM | 105 | 0.19 |
| East 105 St (![L](/src/mta_od_data/bullets/L.svg)) | 4,786 | 7,776 | 2,427 | 2,358 | 104 | 52 | 24,456 | 7:00 AM | 509 | 469 | 10.2 | 1.09 | 8:35 AM | 46 | 0.10 |
| Castle Hill Av (![6](/src/mta_od_data/bullets/6.svg)), Pelham Bay | 4,776 | 6,975 | 380 | 4,396 | 0 | 0 | 13,362 | 5:00 PM | 588 | 576 | 8.3 | 1.02 | 5:17 PM | 89 | 0.15 |
| Fulton St (![G](/src/mta_od_data/bullets/G.svg)), SB | 4,776 | 5,019 | 2,206 | 2,570 | 0 | 0 | 26,513 | 8:00 AM | 483 | 435 | 11.0 | 1.11 | 7:49 AM | 58 | 0.13 |
| 77 St (![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 4,772 | 6,178 | 4,726 | 46 | 0 | 0 | 14,908 | 7:00 AM | 793 | 680 | 7.0 | 1.17 | 7:15 AM | 102 | 0.15 |
| Harlem-148 St (![3](/src/mta_od_data/bullets/3.svg)) | 4,769 | 7,724 | 2,487 | 2,282 | 0 | 0 | 0 | 7:00 AM | 482 | 1,118 | 4.3 | 0.43 | 7:49 AM | 76 | 0.07 |
| Morrison Av-Soundview (![6](/src/mta_od_data/bullets/6.svg)), NB | 4,754 | 6,774 | 545 | 4,208 | 0 | 0 | 13,415 | 5:00 PM | 582 | 539 | 8.8 | 1.08 | 5:27 PM | 85 | 0.16 |
| Rockaway Av (![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 4,753 | 6,513 | 3,474 | 1,278 | 0 | 0 | 12,114 | 8:00 AM | 554 | 796 | 6.0 | 0.70 | 8:52 AM | 85 | 0.11 |
| 62 St (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 4,684 | 5,602 | 2,172 | 2,512 | 2,815 | 2,815 | 24,636 | 7:00 AM | 533 | 842 | 5.6 | 0.63 | 7:26 AM | 62 | 0.07 |
| Gun Hill Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 4,681 | 7,664 | 4,226 | 455 | 5 | 5 | 11,962 | 7:00 AM | 678 | 804 | 5.8 | 0.84 | 8:42 AM | 55 | 0.07 |
| Ralph Av (![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 4,681 | 6,719 | 3,759 | 922 | 0 | 0 | 14,667 | 8:00 AM | 592 | 611 | 7.7 | 0.97 | 7:52 AM | 92 | 0.15 |
| West Farms Sq-E Tremont Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 4,663 | 7,610 | 1,123 | 3,540 | 182 | 182 | 29,268 | 4:00 PM | 463 | 717 | 6.5 | 0.65 | 4:59 PM | 55 | 0.08 |
| Atlantic Av (![L](/src/mta_od_data/bullets/L.svg)) | 4,645 | 3,757 | 2,403 | 2,242 | 246 | 123 | 44,833 | 7:00 AM | 539 | 728 | 6.4 | 0.74 | 7:36 AM | 35 | 0.05 |
| 138 St-Grand Concourse (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 4,633 | 5,352 | 2,602 | 2,031 | 1,151 | 953 | 82,612 | 4:00 PM | 426 | 609 | 7.6 | 0.70 | 8:45 PM | 91 | 0.15 |
| Sterling St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Flatbush | 4,616 | 5,847 | 371 | 4,245 | 0 | 0 | 36,402 | 6:00 PM | 594 | 511 | 9.0 | 1.16 | 6:11 PM | 66 | 0.13 |
| 176 St (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 4,612 | 6,248 | 4,015 | 598 | 0 | 0 | 37,662 | 7:00 AM | 612 | 600 | 7.7 | 1.02 | 7:05 AM | 42 | 0.07 |
| Briarwood (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Jamaica | 4,592 | 5,844 | 620 | 3,972 | 320 | 320 | 37,552 | 6:00 PM | 549 | 709 | 6.5 | 0.78 | 5:08 PM | 52 | 0.07 |
| Rector St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Uptown | 4,572 | 7,515 | 2,873 | 1,699 | 0 | 0 | 17,406 | 8:00 AM | 592 | 675 | 6.8 | 0.88 | 9:42 AM | 44 | 0.06 |
| Lafayette Av (![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 4,562 | 5,322 | 2,896 | 1,666 | 0 | 0 | 30,583 | 8:00 AM | 599 | 853 | 5.3 | 0.70 | 8:13 AM | 60 | 0.07 |
| Myrtle-Willoughby Avs (![G](/src/mta_od_data/bullets/G.svg)), SB | 4,560 | 6,488 | 1,918 | 2,642 | 0 | 0 | 26,870 | 5:00 PM | 464 | 643 | 7.1 | 0.72 | 5:34 PM | 49 | 0.08 |
| Myrtle-Willoughby Avs (![G](/src/mta_od_data/bullets/G.svg)), Queens | 4,558 | 6,475 | 2,701 | 1,858 | 0 | 0 | 28,799 | 8:00 AM | 515 | 642 | 7.1 | 0.80 | 8:20 AM | 52 | 0.08 |
| 36 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 4,536 | 6,865 | 1,663 | 2,873 | 961 | 517 | 45,426 | 10:00 PM | 452 | 791 | 5.7 | 0.57 | 10:43 PM | 59 | 0.07 |
| 238 St (![1](/src/mta_od_data/bullets/1.svg)), Van Cortlandt | 4,531 | 5,380 | 58 | 4,473 | 94 | 47 | 4,270 | 5:00 PM | 631 | 616 | 7.4 | 1.02 | 5:26 PM | 96 | 0.16 |
| Classon Av (![G](/src/mta_od_data/bullets/G.svg)), SB | 4,512 | 5,636 | 2,405 | 2,107 | 0 | 0 | 26,004 | 8:00 AM | 523 | 664 | 6.8 | 0.79 | 6:07 PM | 50 | 0.08 |
| Bedford Park Blvd-Lehman College (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 4,509 | 5,962 | 4,406 | 102 | 0 | 0 | 11,101 | 3:00 PM | 596 | 599 | 7.5 | 1.00 | 3:11 PM | 64 | 0.11 |
| 77 St (![R](/src/mta_od_data/bullets/R.svg)), Bay Ridge | 4,506 | 5,836 | 47 | 4,459 | 0 | 0 | 13,957 | 6:00 PM | 589 | 679 | 6.6 | 0.87 | 6:38 PM | 105 | 0.15 |
| Gun Hill Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 4,503 | 7,395 | 539 | 3,965 | 48 | 26 | 11,033 | 4:00 PM | 506 | 806 | 5.6 | 0.63 | 4:52 PM | 78 | 0.10 |
| Sutter Av-Rutland Rd (![3](/src/mta_od_data/bullets/3.svg)), New Lots | 4,486 | 6,355 | 701 | 3,786 | 18 | 18 | 14,905 | 4:00 PM | 492 | 498 | 9.0 | 0.99 | 5:08 PM | 95 | 0.19 |
| 170 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 4,472 | 7,687 | 3,857 | 614 | 0 | 0 | 23,999 | 7:00 AM | 560 | 1,346 | 3.3 | 0.42 | 7:33 AM | 81 | 0.06 |
| 183 St (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 4,453 | 6,478 | 4,068 | 384 | 0 | 0 | 28,417 | 7:00 AM | 614 | 640 | 7.0 | 0.96 | 7:11 AM | 45 | 0.07 |
| Norwood Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 4,449 | 7,219 | 2,202 | 2,246 | 110 | 55 | 43,179 | 7:00 AM | 485 | 750 | 5.9 | 0.65 | 7:48 AM | 85 | 0.11 |
| Broadway (![G](/src/mta_od_data/bullets/G.svg)), SB | 4,445 | 5,403 | 1,515 | 2,930 | 0 | 0 | 28,441 | 8:00 AM | 469 | 678 | 6.6 | 0.69 | 7:48 AM | 48 | 0.07 |
| Jackson Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 4,408 | 5,876 | 3,656 | 752 | 0 | 0 | 48,323 | 8:00 AM | 573 | 484 | 9.1 | 1.18 | 7:59 AM | 53 | 0.11 |
| 18 Av (![N](/src/mta_od_data/bullets/N.svg)), Manhattan | 4,397 | 4,035 | 3,749 | 648 | 0 | 0 | 20,010 | 7:00 AM | 615 | 526 | 8.4 | 1.17 | 8:53 AM | 69 | 0.13 |
| 238 St (![1](/src/mta_od_data/bullets/1.svg)), Manhattan | 4,380 | 5,160 | 4,372 | 8 | 0 | 0 | 4,670 | 7:00 AM | 625 | 546 | 8.0 | 1.14 | 8:51 AM | 60 | 0.11 |
| Jackson Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 4,349 | 5,814 | 797 | 3,552 | 0 | 0 | 45,278 | 4:00 PM | 442 | 506 | 8.6 | 0.87 | 4:48 PM | 57 | 0.11 |
| Bedford Park Blvd-Lehman College (![4](/src/mta_od_data/bullets/4.svg)), NB | 4,342 | 5,744 | 98 | 4,243 | 0 | 0 | 10,902 | 4:00 PM | 437 | 575 | 7.6 | 0.76 | 7:44 AM | 84 | 0.15 |
| 138 St-Grand Concourse (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 4,328 | 4,955 | 1,925 | 2,403 | 878 | 816 | 77,261 | 3:00 PM | 381 | 610 | 7.1 | 0.62 | 5:34 PM | 84 | 0.14 |
| Hunters Point Av (![7](/src/mta_od_data/bullets/7.svg)), Manhattan | 4,311 | 7,625 | 3,163 | 1,148 | 0 | 0 | 77,656 | 4:00 PM | 583 | 547 | 7.9 | 1.07 | 4:03 PM | 34 | 0.06 |
| Woodhaven Blvd (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Manhattan | 4,292 | 5,122 | 2,366 | 1,926 | 73 | 58 | 18,443 | 7:00 AM | 482 | 446 | 9.6 | 1.08 | 7:22 AM | 40 | 0.09 |
| Howard Beach-JFK Airport (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 4,279 | 4,143 | 3,941 | 338 | 437 | 437 | 10,023 | 5:00 PM | 344 | 754 | 5.7 | 0.46 | 5:51 PM | 99 | 0.13 |
| 18 Av (![N](/src/mta_od_data/bullets/N.svg)), Coney Island | 4,264 | 3,927 | 628 | 3,635 | 0 | 0 | 19,542 | 5:00 PM | 539 | 502 | 8.5 | 1.07 | 5:26 PM | 72 | 0.14 |
| Lorimer St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)), Outbound | 4,256 | 6,529 | 1,627 | 2,629 | 120 | 120 | 29,410 | 5:00 PM | 467 | 489 | 8.7 | 0.95 | 6:32 PM | 56 | 0.11 |
| Rector St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)), Downtown | 4,247 | 6,966 | 1,618 | 2,629 | 0 | 0 | 17,491 | 5:00 PM | 485 | 673 | 6.3 | 0.72 | 4:40 PM | 51 | 0.08 |
| Saratoga Av (![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 4,238 | 5,865 | 3,599 | 639 | 107 | 107 | 14,305 | 7:00 AM | 681 | 487 | 8.7 | 1.40 | 8:00 AM | 104 | 0.21 |
| 20 Av (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 4,237 | 5,497 | 3,822 | 415 | 0 | 0 | 12,158 | 7:00 AM | 657 | 612 | 6.9 | 1.07 | 8:41 AM | 75 | 0.12 |
| Wilson Av (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 4,232 | 5,007 | 3,065 | 1,168 | 0 | 0 | 30,034 | 8:00 AM | 513 | 754 | 5.6 | 0.68 | 8:52 AM | 44 | 0.06 |
| 71 St (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 4,231 | 6,168 | 3,603 | 628 | 0 | 0 | 23,545 | 7:00 AM | 703 | 678 | 6.2 | 1.04 | 8:45 AM | 79 | 0.12 |
| 176 St (![4](/src/mta_od_data/bullets/4.svg)), NB | 4,229 | 5,733 | 574 | 3,655 | 0 | 0 | 35,060 | 5:00 PM | 449 | 580 | 7.3 | 0.78 | 6:08 PM | 61 | 0.11 |
| 183 St (![4](/src/mta_od_data/bullets/4.svg)), NB | 4,201 | 6,119 | 383 | 3,818 | 0 | 0 | 27,104 | 4:00 PM | 494 | 566 | 7.4 | 0.87 | 6:11 PM | 64 | 0.11 |
| 71 St (![D](/src/mta_od_data/bullets/D.svg)), SB | 4,184 | 6,098 | 645 | 3,539 | 0 | 0 | 23,063 | 5:00 PM | 551 | 722 | 5.8 | 0.76 | 6:31 PM | 99 | 0.14 |
| Cleveland St (![J](/src/mta_od_data/bullets/J.svg)) | 4,184 | 7,167 | 2,097 | 2,086 | 35 | 17 | 44,985 | 7:00 AM | 445 | 759 | 5.5 | 0.59 | 7:43 AM | 56 | 0.07 |
| Rockaway Av (![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 4,180 | 5,740 | 3,198 | 982 | 353 | 353 | 11,746 | 7:00 AM | 645 | 447 | 9.3 | 1.44 | 7:58 AM | 78 | 0.17 |
| Ralph Av (![C](/src/mta_od_data/bullets/C.svg)), Outbound | 4,179 | 6,008 | 772 | 3,407 | 0 | 0 | 13,319 | 6:00 PM | 460 | 612 | 6.8 | 0.75 | 6:01 PM | 84 | 0.14 |
| 20 Av (![D](/src/mta_od_data/bullets/D.svg)), SB | 4,141 | 5,370 | 402 | 3,739 | 0 | 0 | 12,016 | 5:00 PM | 588 | 686 | 6.0 | 0.86 | 6:36 PM | 102 | 0.15 |
| Smith-9 Sts (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), NB | 4,141 | 5,395 | 3,228 | 912 | 48 | 48 | 46,941 | 4:00 PM | 408 | 956 | 4.3 | 0.43 | 4:08 PM | 28 | 0.03 |
| Smith-9 Sts (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)), SB | 4,141 | 5,400 | 920 | 3,221 | 48 | 48 | 44,145 | 5:00 PM | 359 | 991 | 4.2 | 0.36 | 6:13 AM | 45 | 0.05 |
| 170 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), NB | 4,122 | 7,104 | 540 | 3,582 | 0 | 0 | 24,482 | 5:00 PM | 408 | 1,370 | 3.0 | 0.30 | 5:02 PM | 77 | 0.06 |
| Botanic Garden (![S](/src/mta_od_data/bullets/S.svg)), Prospect Park | 4,112 | 5,499 | 1,544 | 2,568 | 2,769 | 2,769 | 2,955 | 8:00 AM | 389 | 285 | 14.4 | 1.36 | 8:35 AM | 67 | 0.24 |
| Woodhaven Blvd (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Jamaica | 4,096 | 4,905 | 1,877 | 2,219 | 47 | 44 | 18,022 | 5:00 PM | 399 | 433 | 9.5 | 0.92 | 7:35 AM | 44 | 0.10 |
| Broadway (![G](/src/mta_od_data/bullets/G.svg)), Queens | 4,095 | 4,924 | 2,774 | 1,320 | 0 | 0 | 30,642 | 8:00 AM | 398 | 679 | 6.0 | 0.59 | 8:31 AM | 39 | 0.06 |
| 62 St (![D](/src/mta_od_data/bullets/D.svg)), SB | 4,093 | 4,907 | 2,374 | 1,719 | 2,399 | 2,399 | 24,269 | 4:00 PM | 398 | 852 | 4.8 | 0.47 | 5:59 PM | 48 | 0.06 |
| Brook Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 4,084 | 6,386 | 3,377 | 707 | 0 | 0 | 34,477 | 7:00 AM | 527 | 452 | 9.0 | 1.17 | 7:45 AM | 74 | 0.16 |
| Hunters Point Av (![7](/src/mta_od_data/bullets/7.svg)), Outbound | 4,076 | 7,236 | 1,011 | 3,064 | 0 | 0 | 85,969 | 8:00 AM | 535 | 510 | 8.0 | 1.05 | 5:58 AM | 35 | 0.07 |
| Knickerbocker Av (![M](/src/mta_od_data/bullets/M.svg)), Inbound | 4,067 | 5,389 | 2,717 | 1,351 | 0 | 0 | 12,325 | 8:00 AM | 508 | 475 | 8.6 | 1.07 | 8:11 AM | 60 | 0.13 |
| 103 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Uptown | 4,030 | 5,278 | 857 | 3,173 | 1 | 1 | 27,936 | 5:00 PM | 410 | 645 | 6.3 | 0.64 | 6:05 PM | 51 | 0.08 |
| 103 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)), Downtown | 4,019 | 5,274 | 3,168 | 852 | 1 | 1 | 28,017 | 8:00 AM | 570 | 645 | 6.2 | 0.88 | 8:45 AM | 61 | 0.09 |
| Lorimer St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)), Manhattan | 4,016 | 6,134 | 2,484 | 1,532 | 120 | 120 | 32,389 | 8:00 AM | 540 | 489 | 8.2 | 1.10 | 8:28 AM | 52 | 0.11 |
| 20 Av (![N](/src/mta_od_data/bullets/N.svg)), Manhattan | 4,000 | 4,192 | 3,524 | 477 | 0 | 0 | 17,135 | 7:00 AM | 578 | 651 | 6.1 | 0.89 | 8:21 AM | 65 | 0.10 |
| Rockaway Av (![C](/src/mta_od_data/bullets/C.svg)), Outbound | 3,966 | 5,464 | 956 | 3,010 | 0 | 0 | 11,082 | 5:00 PM | 404 | 934 | 4.2 | 0.43 | 5:06 PM | 72 | 0.08 |
| Wilson Av (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 3,966 | 4,671 | 1,009 | 2,957 | 0 | 0 | 27,824 | 6:00 PM | 388 | 754 | 5.3 | 0.51 | 4:53 PM | 30 | 0.04 |
| Marble Hill-225 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 3,953 | 5,608 | 3,782 | 170 | 0 | 0 | 16,055 | 7:00 AM | 548 | 444 | 8.9 | 1.24 | 8:54 AM | 55 | 0.12 |
| Neck Rd (![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 3,921 | 4,915 | 3,317 | 604 | 0 | 0 | 11,731 | 7:00 AM | 658 | 435 | 9.0 | 1.51 | 7:07 AM | 77 | 0.18 |
| Bergen St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Outbound | 3,912 | 4,253 | 700 | 3,212 | 9 | 9 | 40,187 | 6:00 PM | 548 | 417 | 9.4 | 1.31 | 5:59 PM | 61 | 0.15 |
| Beverly Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 3,911 | 4,703 | 3,748 | 163 | 0 | 0 | 21,715 | 7:00 AM | 643 | 518 | 7.5 | 1.24 | 7:25 AM | 57 | 0.11 |
| Westchester Sq-E Tremont Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 3,908 | 6,909 | 3,684 | 223 | 0 | 0 | 9,143 | 7:00 AM | 433 | 567 | 6.9 | 0.76 | 6:13 AM | 47 | 0.08 |
| Marble Hill-225 St (![1](/src/mta_od_data/bullets/1.svg)), The Bronx | 3,886 | 5,511 | 157 | 3,730 | 0 | 0 | 15,638 | 5:00 PM | 460 | 455 | 8.5 | 1.01 | 4:17 PM | 45 | 0.10 |
| Eastern Pkwy-Brooklyn Museum (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Outbound | 3,882 | 4,418 | 715 | 3,167 | 180 | 176 | 33,954 | 6:00 PM | 493 | 564 | 6.9 | 0.87 | 6:03 PM | 60 | 0.11 |
| Eastern Pkwy-Brooklyn Museum (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 3,869 | 4,406 | 3,056 | 813 | 171 | 171 | 32,212 | 8:00 AM | 590 | 566 | 6.8 | 1.04 | 8:35 AM | 46 | 0.08 |
| Bowery (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Downtown, platform unknown | 3,836 | 4,969 | 1,590 | 2,247 | 0 | 0 | 25,009 | 8:00 AM | 303 | | | | 9:08 AM | 32 | |
| Bergen St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 3,812 | 4,162 | 3,148 | 664 | 9 | 9 | 38,185 | 8:00 AM | 711 | 418 | 9.1 | 1.70 | 8:14 AM | 58 | 0.14 |
| Botanic Garden (![S](/src/mta_od_data/bullets/S.svg)), Franklin Av | 3,792 | 5,009 | 2,519 | 1,273 | 2,552 | 2,552 | 2,502 | 8:00 AM | 322 | 277 | 13.7 | 1.16 | 6:13 PM | 43 | 0.16 |
| Mt Eden Av (![4](/src/mta_od_data/bullets/4.svg)), Manhattan | 3,791 | 5,576 | 3,239 | 552 | 0 | 0 | 41,125 | 7:00 AM | 533 | 602 | 6.3 | 0.88 | 7:06 AM | 35 | 0.06 |
| Fort Hamilton Pkwy (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 3,789 | 4,401 | 2,790 | 999 | 0 | 0 | 27,254 | 8:00 AM | 444 | 595 | 6.4 | 0.75 | 7:09 AM | 45 | 0.07 |
| Westchester Sq-E Tremont Av (![6](/src/mta_od_data/bullets/6.svg)), Pelham Bay | 3,778 | 6,674 | 212 | 3,566 | 0 | 0 | 8,580 | 8:00 AM | 355 | 572 | 6.6 | 0.62 | 8:15 AM | 63 | 0.11 |
| Brook Av (![6](/src/mta_od_data/bullets/6.svg)), NB | 3,772 | 5,897 | 706 | 3,066 | 0 | 0 | 30,268 | 5:00 PM | 363 | 379 | 10.0 | 0.96 | 6:16 PM | 54 | 0.14 |
| Fort Hamilton Pkwy (![D](/src/mta_od_data/bullets/D.svg)), SB | 3,759 | 4,367 | 1,002 | 2,757 | 0 | 0 | 26,250 | 5:00 PM | 350 | 644 | 5.8 | 0.54 | 6:25 PM | 46 | 0.07 |
| 20 Av (![N](/src/mta_od_data/bullets/N.svg)), Coney Island | 3,752 | 3,934 | 463 | 3,289 | 0 | 0 | 16,882 | 5:00 PM | 435 | 548 | 6.8 | 0.79 | 7:37 AM | 67 | 0.12 |
| Saratoga Av (![3](/src/mta_od_data/bullets/3.svg)), New Lots | 3,711 | 5,154 | 610 | 3,101 | 107 | 107 | 12,505 | 6:00 PM | 420 | 460 | 8.1 | 0.91 | 5:10 PM | 87 | 0.19 |
| 163 St-Amsterdam Av (![C](/src/mta_od_data/bullets/C.svg)), Downtown | 3,705 | 5,250 | 3,023 | 682 | 0 | 0 | 8,504 | 7:00 AM | 414 | 730 | 5.1 | 0.57 | 7:15 AM | 66 | 0.09 |
| E 149 St (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 3,698 | 5,109 | 3,122 | 576 | 0 | 0 | 29,372 | 7:00 AM | 563 | 467 | 7.9 | 1.21 | 7:42 AM | 84 | 0.18 |
| 190 St (![A](/src/mta_od_data/bullets/A.svg)), Downtown | 3,681 | 5,462 | 3,498 | 183 | 0 | 0 | 12,676 | 8:00 AM | 598 | 900 | 4.1 | 0.66 | 7:33 AM | 68 | 0.08 |
| 190 St (![A](/src/mta_od_data/bullets/A.svg)), Uptown | 3,680 | 5,451 | 148 | 3,532 | 0 | 0 | 12,345 | 6:00 PM | 435 | 900 | 4.1 | 0.48 | 6:40 PM | 68 | 0.08 |
| 80 St (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 3,672 | 5,035 | 3,251 | 421 | 90 | 90 | 29,729 | 7:00 AM | 546 | 688 | 5.3 | 0.79 | 7:40 AM | 68 | 0.10 |
| 21 St (![G](/src/mta_od_data/bullets/G.svg)) | 3,668 | 3,979 | 1,766 | 1,903 | 0 | 0 | 61,393 | 5:00 PM | 364 | 1,177 | 3.1 | 0.31 | 8:41 AM | 33 | 0.03 |
| St Lawrence Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 3,661 | 4,839 | 3,041 | 620 | 0 | 0 | 13,860 | 7:00 AM | 534 | 575 | 6.4 | 0.93 | 7:22 AM | 73 | 0.13 |
| Sutphin Blvd (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 3,656 | 4,711 | 3,339 | 316 | 0 | 0 | 25,534 | 7:00 AM | 469 | 690 | 5.3 | 0.68 | 5:20 AM | 49 | 0.07 |
| Beverly Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Flatbush | 3,652 | 4,394 | 166 | 3,486 | 0 | 0 | 20,399 | 6:00 PM | 471 | 518 | 7.0 | 0.91 | 6:19 PM | 52 | 0.10 |
| 174-175 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 3,646 | 5,670 | 3,125 | 521 | 0 | 0 | 21,487 | 7:00 AM | 361 | 1,330 | 2.7 | 0.27 | 7:31 AM | 56 | 0.04 |
| 182-183 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 3,638 | 5,433 | 3,294 | 345 | 0 | 0 | 15,046 | 7:00 AM | 466 | 1,702 | 2.1 | 0.27 | 7:28 AM | 72 | 0.04 |
| Neck Rd (![Q](/src/mta_od_data/bullets/Q.svg)), SB | 3,618 | 4,538 | 614 | 3,004 | 0 | 0 | 16,523 | 5:00 PM | 497 | 423 | 8.5 | 1.17 | 5:26 PM | 82 | 0.19 |
| Central Av (![M](/src/mta_od_data/bullets/M.svg)), Inbound | 3,603 | 5,111 | 2,732 | 871 | 0 | 0 | 14,171 | 8:00 AM | 561 | 521 | 6.9 | 1.08 | 8:13 AM | 76 | 0.15 |
| 39 Av-Dutch Kills (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Astoria | 3,591 | 2,890 | 423 | 3,168 | 0 | 0 | 46,660 | 6:00 PM | 355 | 586 | 6.1 | 0.61 | 5:31 PM | 35 | 0.06 |
| Kingston Av (![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 3,579 | 4,998 | 3,137 | 442 | 0 | 0 | 17,239 | 8:00 AM | 432 | 557 | 6.4 | 0.77 | 8:07 AM | 70 | 0.13 |
| 36 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 3,544 | 5,549 | 2,320 | 1,223 | 73 | 73 | 40,591 | 8:00 AM | 458 | 789 | 4.5 | 0.58 | 8:52 AM | 34 | 0.04 |
| 80 St (![A](/src/mta_od_data/bullets/A.svg)), Outbound | 3,540 | 4,860 | 377 | 3,163 | 90 | 90 | 27,160 | 5:00 PM | 426 | 643 | 5.5 | 0.66 | 7:01 PM | 56 | 0.09 |
| E 149 St (![6](/src/mta_od_data/bullets/6.svg)), NB | 3,527 | 4,888 | 620 | 2,906 | 0 | 0 | 25,559 | 4:00 PM | 425 | 504 | 7.0 | 0.84 | 6:20 PM | 57 | 0.11 |
| Freeman St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 3,527 | 4,807 | 2,984 | 544 | 0 | 0 | 37,463 | 7:00 AM | 503 | 474 | 7.4 | 1.06 | 7:52 AM | 51 | 0.11 |
| 25 Av (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 3,523 | 5,451 | 3,167 | 357 | 0 | 0 | 4,572 | 7:00 AM | 626 | 699 | 5.0 | 0.90 | 8:37 AM | 67 | 0.10 |
| Mt Eden Av (![4](/src/mta_od_data/bullets/4.svg)), NB | 3,513 | 5,175 | 553 | 2,960 | 0 | 0 | 38,162 | 5:00 PM | 359 | 567 | 6.2 | 0.63 | 6:07 PM | 50 | 0.09 |
| 39 Av-Dutch Kills (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)), Manhattan | 3,503 | 2,822 | 3,154 | 349 | 0 | 0 | 47,891 | 8:00 AM | 491 | 638 | 5.5 | 0.77 | 8:57 AM | 43 | 0.07 |
| Bowery (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 3,487 | 4,516 | 1,902 | 1,585 | 0 | 0 | 21,722 | 5:00 PM | 396 | 672 | 5.2 | 0.59 | 6:41 PM | 27 | 0.04 |
| Sutphin Blvd (![F](/src/mta_od_data/bullets/F.svg)), Jamaica | 3,482 | 4,498 | 332 | 3,150 | 0 | 0 | 24,710 | 5:00 PM | 386 | 695 | 5.0 | 0.55 | 5:10 PM | 42 | 0.06 |
| 25 St (![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 3,478 | 4,357 | 2,646 | 832 | 49 | 49 | 39,194 | 8:00 AM | 445 | 673 | 5.2 | 0.66 | 8:43 AM | 42 | 0.06 |
| Freeman St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 3,474 | 4,743 | 571 | 2,904 | 0 | 0 | 35,122 | 5:00 PM | 380 | 437 | 8.0 | 0.87 | 5:13 PM | 51 | 0.12 |
| Broad Channel (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)), Rockaways | 3,467 | 6,904 | 1,775 | 1,692 | 3,226 | 1,753 | 7,641 | 3:00 PM | 281 | 799 | 4.3 | 0.35 | 5:00 PM | 96 | 0.12 |
| Avenue U (![N](/src/mta_od_data/bullets/N.svg)), Manhattan | 3,423 | 3,589 | 3,116 | 307 | 0 | 0 | 6,037 | 7:00 AM | 574 | 818 | 4.2 | 0.70 | 8:46 AM | 65 | 0.08 |
| Alabama Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | 3,414 | 4,598 | 1,733 | 1,681 | 37 | 19 | 53,183 | 7:00 AM | 324 | 854 | 4.0 | 0.38 | 7:53 AM | 31 | 0.04 |
| 25 Av (![D](/src/mta_od_data/bullets/D.svg)), Coney Island | 3,409 | 5,272 | 339 | 3,070 | 0 | 0 | 4,651 | 6:00 PM | 451 | 663 | 5.1 | 0.68 | 6:40 PM | 81 | 0.12 |
| 65 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Manhattan | 3,409 | 4,223 | 2,003 | 1,406 | 5 | 5 | 30,545 | 7:00 AM | 392 | 687 | 5.0 | 0.57 | 7:06 AM | 33 | 0.05 |
| Knickerbocker Av (![M](/src/mta_od_data/bullets/M.svg)), Middle Village | 3,407 | 4,543 | 1,191 | 2,216 | 0 | 0 | 12,159 | 6:00 PM | 353 | 452 | 7.5 | 0.78 | 5:46 PM | 54 | 0.12 |
| Broad Channel (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)), Inbound | 3,403 | 6,685 | 1,661 | 1,742 | 3,159 | 1,720 | 8,700 | 7:00 AM | 283 | 791 | 4.3 | 0.36 | 6:30 AM | 123 | 0.16 |
| President St-Medgar Evers College (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Flatbush | 3,400 | 4,434 | 524 | 2,876 | 2 | 1 | 40,123 | 6:00 PM | 403 | 517 | 6.6 | 0.78 | 6:01 PM | 40 | 0.08 |
| New Lots Av (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 3,378 | 5,212 | 3,165 | 213 | 372 | 372 | 14,898 | 7:00 AM | 425 | 350 | 9.6 | 1.21 | 7:33 AM | 39 | 0.11 |
| Gun Hill Rd (![5](/src/mta_od_data/bullets/5.svg)), Eastchester | 3,370 | 4,782 | 67 | 3,303 | 0 | 0 | 5,385 | 5:00 PM | 438 | 748 | 4.5 | 0.58 | 5:59 PM | 103 | 0.14 |
| Gun Hill Rd (![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 3,370 | 4,782 | 3,303 | 68 | 0 | 0 | 5,661 | 7:00 AM | 547 | 594 | 5.7 | 0.92 | 7:41 AM | 98 | 0.16 |
| New Lots Av (![L](/src/mta_od_data/bullets/L.svg)), Canarsie | 3,370 | 5,202 | 209 | 3,161 | 372 | 372 | 13,760 | 5:00 PM | 390 | 355 | 9.5 | 1.10 | 4:16 PM | 42 | 0.12 |
| Beverley Rd (![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 3,369 | 3,581 | 2,900 | 469 | 0 | 0 | 27,900 | 8:00 AM | 492 | 576 | 5.8 | 0.85 | 8:30 AM | 54 | 0.09 |
| Pennsylvania Av (![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 3,368 | 5,359 | 3,321 | 47 | 260 | 260 | 6,431 | 7:00 AM | 452 | 485 | 6.9 | 0.93 | 7:55 AM | 79 | 0.16 |
| Ditmas Av (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 3,364 | 4,496 | 2,680 | 684 | 0 | 0 | 15,458 | 8:00 AM | 473 | 770 | 4.4 | 0.61 | 7:45 AM | 68 | 0.09 |
| Rockaway Av (![3](/src/mta_od_data/bullets/3.svg)), New Lots | 3,326 | 4,553 | 870 | 2,456 | 353 | 353 | 10,659 | 4:00 PM | 325 | 427 | 7.8 | 0.76 | 5:11 PM | 59 | 0.14 |
| Beverley Rd (![Q](/src/mta_od_data/bullets/Q.svg)), SB | 3,281 | 3,489 | 476 | 2,804 | 0 | 0 | 31,274 | 6:00 PM | 409 | 590 | 5.6 | 0.69 | 6:02 PM | 54 | 0.09 |
| Avenue U (![N](/src/mta_od_data/bullets/N.svg)), Coney Island | 3,258 | 3,413 | 250 | 3,008 | 0 | 0 | 6,277 | 6:00 PM | 394 | 850 | 3.8 | 0.46 | 4:50 PM | 63 | 0.07 |
| Allerton Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 3,250 | 5,663 | 2,958 | 292 | 0 | 0 | 17,674 | 7:00 AM | 529 | 588 | 5.5 | 0.90 | 8:45 AM | 47 | 0.08 |
| President St-Medgar Evers College (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 3,240 | 4,228 | 2,737 | 503 | 0 | 0 | 42,595 | 8:00 AM | 477 | 515 | 6.3 | 0.93 | 8:09 AM | 44 | 0.08 |
| 182-183 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), NB | 3,210 | 4,809 | 259 | 2,951 | 0 | 0 | 15,796 | 3:00 PM | 331 | 1,722 | 1.9 | 0.19 | 3:44 PM | 56 | 0.03 |
| 25 St (![R](/src/mta_od_data/bullets/R.svg)), SB | 3,186 | 3,980 | 709 | 2,477 | 49 | 49 | 35,074 | 5:00 PM | 357 | 672 | 4.7 | 0.53 | 4:37 PM | 41 | 0.06 |
| 75 St-Elderts Ln (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Manhattan | 3,178 | 3,775 | 2,079 | 1,099 | 15 | 15 | 18,417 | 7:00 AM | 354 | 392 | 8.1 | 0.90 | 7:44 AM | 61 | 0.16 |
| Allerton Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 3,167 | 5,521 | 283 | 2,884 | 0 | 0 | 16,323 | 6:00 PM | 363 | 587 | 5.4 | 0.62 | 4:48 PM | 64 | 0.11 |
| Ditmas Av (![F](/src/mta_od_data/bullets/F.svg)), SB | 3,162 | 4,216 | 654 | 2,508 | 0 | 0 | 13,492 | 6:00 PM | 327 | 648 | 4.9 | 0.50 | 5:35 PM | 43 | 0.07 |
| 174-175 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), NB | 3,157 | 4,919 | 397 | 2,760 | 0 | 0 | 22,262 | 8:00 AM | 258 | 1,300 | 2.4 | 0.20 | 5:03 PM | 51 | 0.04 |
| 75 St-Elderts Ln (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Jamaica | 3,155 | 3,753 | 1,112 | 2,042 | 15 | 15 | 18,352 | 7:00 AM | 349 | 465 | 6.8 | 0.75 | 7:33 AM | 45 | 0.10 |
| Central Av (![M](/src/mta_od_data/bullets/M.svg)), Middle Village | 3,139 | 4,483 | 754 | 2,385 | 0 | 0 | 13,622 | 6:00 PM | 391 | 502 | 6.3 | 0.78 | 6:02 PM | 68 | 0.14 |
| St Lawrence Av (![6](/src/mta_od_data/bullets/6.svg)), NB | 3,089 | 4,089 | 418 | 2,672 | 0 | 0 | 11,289 | 5:00 PM | 314 | 542 | 5.7 | 0.58 | 5:59 PM | 50 | 0.09 |
| Howard Beach-JFK Airport (![A](/src/mta_od_data/bullets/A.svg)), Rockaways | 3,080 | 3,315 | 352 | 2,728 | 437 | 437 | 8,981 | 5:00 PM | 287 | 860 | 3.6 | 0.33 | 4:53 PM | 65 | 0.08 |
| 163 St-Amsterdam Av (![C](/src/mta_od_data/bullets/C.svg)), Uptown | 3,071 | 4,353 | 373 | 2,698 | 0 | 0 | 6,201 | 5:00 PM | 332 | 719 | 4.3 | 0.46 | 5:21 PM | 71 | 0.10 |
| Pennsylvania Av (![3](/src/mta_od_data/bullets/3.svg)), New Lots | 3,047 | 4,838 | 49 | 2,998 | 260 | 260 | 5,578 | 5:00 PM | 339 | 520 | 5.9 | 0.65 | 5:14 PM | 76 | 0.15 |
| Buhre Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 3,024 | 4,299 | 2,941 | 84 | 0 | 0 | 4,870 | 7:00 AM | 641 | 592 | 5.1 | 1.08 | 8:47 AM | 64 | 0.11 |
| Kingston Av (![3](/src/mta_od_data/bullets/3.svg)), Outbound | 3,021 | 4,236 | 452 | 2,569 | 0 | 0 | 18,824 | 5:00 PM | 361 | 557 | 5.4 | 0.65 | 5:24 PM | 53 | 0.09 |
| 18 Av (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 3,020 | 4,139 | 2,350 | 670 | 0 | 0 | 13,793 | 7:00 AM | 418 | 958 | 3.2 | 0.44 | 7:43 AM | 52 | 0.05 |
| Avenue H (![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 3,014 | 3,928 | 2,240 | 774 | 0 | 0 | 20,540 | 8:00 AM | 427 | 309 | 9.8 | 1.38 | 8:58 AM | 41 | 0.13 |
| 85 St-Forest Pkwy (![J](/src/mta_od_data/bullets/J.svg)), Manhattan | 2,969 | 5,478 | 1,693 | 1,276 | 19 | 19 | 18,066 | 7:00 AM | 369 | 424 | 7.0 | 0.87 | 7:36 AM | 56 | 0.13 |
| 50 St (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 2,965 | 3,589 | 1,891 | 1,073 | 0 | 0 | 26,362 | 8:00 AM | 376 | 694 | 4.3 | 0.54 | 8:26 AM | 30 | 0.04 |
| Avenue H (![Q](/src/mta_od_data/bullets/Q.svg)), SB | 2,955 | 3,855 | 770 | 2,185 | 0 | 0 | 25,765 | 6:00 PM | 286 | 414 | 7.1 | 0.69 | 4:59 PM | 41 | 0.10 |
| Park Pl (![S](/src/mta_od_data/bullets/S.svg)) | 2,940 | 3,599 | 1,509 | 1,431 | 0 | 0 | 8,535 | 8:00 AM | 286 | 216 | 13.6 | 1.32 | 8:12 AM | 29 | 0.13 |
| Flushing Av (![G](/src/mta_od_data/bullets/G.svg)), SB | 2,932 | 2,797 | 1,244 | 1,688 | 0 | 0 | 28,268 | 8:00 AM | 294 | 770 | 3.8 | 0.38 | 9:19 AM | 35 | 0.04 |
| 18 Av (![F](/src/mta_od_data/bullets/F.svg)), SB | 2,911 | 3,987 | 630 | 2,282 | 0 | 0 | 11,865 | 5:00 PM | 309 | 933 | 3.1 | 0.33 | 4:13 PM | 37 | 0.04 |
| 233 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 2,909 | 5,192 | 2,856 | 53 | 0 | 0 | 5,438 | 7:00 AM | 389 | 618 | 4.7 | 0.63 | 8:37 AM | 38 | 0.06 |
| 65 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)), Outbound | 2,898 | 3,604 | 1,195 | 1,703 | 5 | 5 | 36,088 | 4:00 PM | 275 | 682 | 4.2 | 0.40 | 3:43 PM | 25 | 0.04 |
| Buhre Av (![6](/src/mta_od_data/bullets/6.svg)), Pelham Bay | 2,889 | 4,100 | 61 | 2,828 | 0 | 0 | 4,490 | 5:00 PM | 400 | 567 | 5.1 | 0.71 | 5:23 PM | 65 | 0.12 |
| 50 St (![D](/src/mta_od_data/bullets/D.svg)), SB | 2,870 | 3,477 | 1,071 | 1,799 | 0 | 0 | 25,453 | 5:00 PM | 276 | 658 | 4.4 | 0.42 | 8:28 AM | 34 | 0.05 |
| 75 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 2,845 | 3,954 | 2,428 | 416 | 27 | 27 | 49,297 | 8:00 AM | 463 | 701 | 4.1 | 0.66 | 8:42 AM | 35 | 0.05 |
| 85 St-Forest Pkwy (![J](/src/mta_od_data/bullets/J.svg)), Jamaica | 2,832 | 5,241 | 1,225 | 1,607 | 19 | 19 | 17,730 | 5:00 PM | 269 | 421 | 6.7 | 0.64 | 5:40 PM | 63 | 0.15 |
| 75 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)), Jamaica | 2,814 | 3,922 | 382 | 2,432 | 27 | 27 | 48,971 | 5:00 PM | 371 | 695 | 4.1 | 0.53 | 7:03 PM | 33 | 0.05 |
| Flushing Av (![G](/src/mta_od_data/bullets/G.svg)), Queens | 2,814 | 2,676 | 1,638 | 1,176 | 0 | 0 | 30,324 | 5:00 PM | 264 | 798 | 3.5 | 0.33 | 5:52 PM | 26 | 0.03 |
| 233 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 2,804 | 5,007 | 47 | 2,758 | 0 | 0 | 5,034 | 4:00 PM | 316 | 592 | 4.7 | 0.53 | 4:56 PM | 52 | 0.09 |
| Chauncey St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Manhattan | 2,753 | 3,972 | 1,515 | 1,238 | 14 | 14 | 16,344 | 8:00 AM | 278 | 492 | 5.6 | 0.56 | 8:47 AM | 39 | 0.08 |
| Nostrand Av (![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 2,740 | 4,340 | 2,070 | 670 | 0 | 0 | 19,706 | 8:00 AM | 380 | 561 | 4.9 | 0.68 | 8:10 AM | 54 | 0.10 |
| W 8 St-NY Aquarium (![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Coney Island Q | 2,701 | 3,371 | 56 | 2,645 | 937 | 937 | 8,931 | 6:00 PM | 282 | 676 | 4.0 | 0.42 | 5:43 PM | 66 | 0.10 |
| Neptune Av (![F](/src/mta_od_data/bullets/F.svg)) | 2,667 | 3,329 | 1,317 | 1,349 | 0 | 0 | 8,448 | 7:00 AM | 312 | 877 | 3.0 | 0.36 | 7:44 AM | 33 | 0.04 |
| Pelham Pkwy (![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 2,639 | 3,755 | 2,461 | 178 | 0 | 0 | 8,786 | 7:00 AM | 498 | 718 | 3.7 | 0.69 | 7:43 AM | 79 | 0.11 |
| Sutter Av (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 2,632 | 4,109 | 2,017 | 615 | 307 | 307 | 21,426 | 7:00 AM | 306 | 339 | 7.8 | 0.90 | 7:36 AM | 27 | 0.08 |
| Van Siclen Av (![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 2,627 | 3,412 | 2,360 | 267 | 3 | 3 | 6,292 | 7:00 AM | 432 | 619 | 4.2 | 0.70 | 7:44 AM | 75 | 0.12 |
| Intervale Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 2,626 | 3,521 | 2,142 | 484 | 0 | 0 | 43,522 | 7:00 AM | 328 | 474 | 5.5 | 0.69 | 7:56 AM | 32 | 0.07 |
| Nostrand Av (![3](/src/mta_od_data/bullets/3.svg)), Outbound | 2,622 | 4,172 | 795 | 1,828 | 0 | 0 | 20,598 | 5:00 PM | 335 | 562 | 4.7 | 0.60 | 5:22 PM | 48 | 0.08 |
| Ocean Pkwy (![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan | 2,594 | 3,615 | 2,184 | 409 | 0 | 0 | 10,751 | 7:00 AM | 289 | 886 | 2.9 | 0.33 | 8:42 AM | 34 | 0.04 |
| Pelham Pkwy (![5](/src/mta_od_data/bullets/5.svg)), Eastchester | 2,556 | 3,660 | 226 | 2,330 | 0 | 0 | 8,462 | 6:00 PM | 322 | 718 | 3.6 | 0.45 | 5:56 PM | 80 | 0.11 |
| Sutter Av (![L](/src/mta_od_data/bullets/L.svg)), Canarsie | 2,538 | 3,960 | 549 | 1,989 | 307 | 307 | 20,566 | 4:00 PM | 228 | 415 | 6.1 | 0.55 | 4:38 PM | 20 | 0.05 |
| Longwood Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 2,534 | 3,477 | 1,967 | 567 | 0 | 0 | 27,981 | 7:00 AM | 341 | 552 | 4.6 | 0.62 | 7:40 AM | 41 | 0.08 |
| 88 St (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 2,527 | 3,482 | 2,312 | 215 | 96 | 96 | 27,839 | 7:00 AM | 472 | 768 | 3.3 | 0.62 | 7:38 AM | 56 | 0.07 |
| Bay 50 St (![D](/src/mta_od_data/bullets/D.svg)), Coney Island | 2,514 | 3,052 | 527 | 1,987 | 0 | 0 | 3,004 | 7:00 AM | 250 | 674 | 3.7 | 0.37 | 7:41 AM | 56 | 0.08 |
| Ocean Pkwy (![Q](/src/mta_od_data/bullets/Q.svg)), Coney Island | 2,514 | 3,499 | 430 | 2,084 | 0 | 0 | 11,146 | 6:00 PM | 252 | 953 | 2.6 | 0.26 | 5:33 PM | 40 | 0.04 |
| Bay 50 St (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 2,509 | 3,044 | 2,018 | 491 | 0 | 0 | 2,911 | 7:00 AM | 366 | 712 | 3.5 | 0.51 | 7:36 AM | 50 | 0.07 |
| Intervale Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 2,487 | 3,344 | 498 | 1,989 | 0 | 0 | 40,903 | 4:00 PM | 244 | 468 | 5.3 | 0.52 | 5:10 PM | 33 | 0.07 |
| Kings Hwy (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 2,478 | 3,859 | 2,022 | 456 | 0 | 0 | 8,134 | 7:00 AM | 360 | 917 | 2.7 | 0.39 | 7:36 AM | 46 | 0.05 |
| 145 St (![3](/src/mta_od_data/bullets/3.svg)), Downtown | 2,474 | 3,481 | 2,474 | 0 | 0 | 0 | 2,487 | 7:00 AM | 375 | 351 | 7.0 | 1.07 | 7:11 AM | 54 | 0.15 |
| 88 St (![A](/src/mta_od_data/bullets/A.svg)), Outbound | 2,460 | 3,388 | 198 | 2,262 | 96 | 96 | 25,275 | 5:00 PM | 334 | 672 | 3.7 | 0.50 | 7:03 PM | 43 | 0.06 |
| 104 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Manhattan | 2,428 | 3,096 | 1,122 | 1,305 | 1 | 1 | 17,972 | 7:00 AM | 211 | 417 | 5.8 | 0.51 | 7:28 AM | 44 | 0.11 |
| Hewes St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)), Manhattan | 2,402 | 3,749 | 1,708 | 694 | 29 | 29 | 34,179 | 8:00 AM | 312 | 523 | 4.6 | 0.60 | 8:20 AM | 39 | 0.08 |
| Cypress Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 2,383 | 3,840 | 1,999 | 384 | 0 | 0 | 33,185 | 7:00 AM | 293 | 372 | 6.4 | 0.79 | 7:44 AM | 43 | 0.12 |
| Van Siclen Av (![C](/src/mta_od_data/bullets/C.svg)), Outbound | 2,378 | 3,096 | 203 | 2,175 | 3 | 3 | 5,666 | 5:00 PM | 324 | 595 | 4.0 | 0.54 | 5:04 PM | 64 | 0.11 |
| 104 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Jamaica | 2,369 | 3,030 | 1,305 | 1,064 | 1 | 1 | 17,936 | 7:00 AM | 276 | 410 | 5.8 | 0.67 | 7:37 AM | 37 | 0.09 |
| Longwood Av (![6](/src/mta_od_data/bullets/6.svg)), NB | 2,368 | 3,271 | 521 | 1,847 | 0 | 0 | 24,332 | 4:00 PM | 220 | 533 | 4.4 | 0.41 | 6:22 PM | 31 | 0.06 |
| Shepherd Av (![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 2,368 | 3,839 | 1,983 | 385 | 1 | 1 | 4,576 | 7:00 AM | 313 | 431 | 5.5 | 0.73 | 7:42 AM | 57 | 0.13 |
| 145 St (![3](/src/mta_od_data/bullets/3.svg)), Harlem | 2,329 | 3,278 | 0 | 2,329 | 0 | 0 | 2,282 | 5:00 PM | 256 | 355 | 6.6 | 0.72 | 6:34 PM | 35 | 0.10 |
| Baychester Av (![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 2,326 | 4,449 | 2,306 | 20 | 0 | 0 | 3,423 | 7:00 AM | 370 | 654 | 3.6 | 0.57 | 7:38 AM | 63 | 0.10 |
| Kings Hwy (![F](/src/mta_od_data/bullets/F.svg)), SB | 2,318 | 3,620 | 391 | 1,928 | 0 | 0 | 6,393 | 6:00 PM | 253 | 959 | 2.4 | 0.26 | 6:16 PM | 39 | 0.04 |
| Morris Park (![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 2,305 | 2,890 | 2,223 | 82 | 0 | 0 | 11,165 | 7:00 AM | 478 | 579 | 4.0 | 0.82 | 7:44 AM | 80 | 0.14 |
| W 8 St-NY Aquarium (![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan Q | 2,304 | 2,867 | 2,242 | 63 | 695 | 695 | 8,919 | 5:00 PM | 235 | 716 | 3.2 | 0.33 | 4:48 PM | 54 | 0.08 |
| Nereid Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 2,296 | 3,903 | 2,236 | 60 | 120 | 60 | 3,254 | 6:00 AM | 397 | 589 | 3.9 | 0.67 | 6:23 AM | 62 | 0.11 |
| Avenue N (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 2,295 | 3,344 | 1,944 | 351 | 0 | 0 | 11,335 | 8:00 AM | 368 | 709 | 3.2 | 0.52 | 7:39 AM | 53 | 0.07 |
| 225 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 2,292 | 4,189 | 2,220 | 72 | 0 | 0 | 8,221 | 7:00 AM | 369 | 626 | 3.7 | 0.59 | 8:39 AM | 37 | 0.06 |
| Bushwick Av-Aberdeen St (![L](/src/mta_od_data/bullets/L.svg)), Manhattan | 2,271 | 2,438 | 1,680 | 591 | 0 | 0 | 29,522 | 7:00 AM | 251 | 590 | 3.9 | 0.43 | 8:51 AM | 22 | 0.04 |
| Avenue X (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 2,250 | 2,942 | 1,834 | 416 | 0 | 0 | 5,663 | 7:00 AM | 342 | 649 | 3.5 | 0.53 | 7:33 AM | 50 | 0.08 |
| Baychester Av (![5](/src/mta_od_data/bullets/5.svg)), Eastchester | 2,250 | 4,305 | 25 | 2,225 | 5 | 2 | 3,226 | 6:00 PM | 293 | 609 | 3.7 | 0.48 | 6:01 PM | 66 | 0.11 |
| Hewes St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)), Outbound | 2,242 | 3,491 | 642 | 1,600 | 29 | 29 | 31,397 | 5:00 PM | 244 | 522 | 4.3 | 0.47 | 5:56 PM | 38 | 0.07 |
| Chauncey St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Outbound | 2,241 | 3,248 | 1,000 | 1,241 | 14 | 14 | 16,342 | 6:00 PM | 229 | 492 | 4.6 | 0.47 | 6:03 PM | 40 | 0.08 |
| Avenue P (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 2,237 | 2,888 | 1,883 | 354 | 0 | 0 | 9,803 | 8:00 AM | 384 | 617 | 3.6 | 0.62 | 7:38 AM | 61 | 0.10 |
| 111 St (![J](/src/mta_od_data/bullets/J.svg)), Manhattan | 2,215 | 1,389 | 1,058 | 1,157 | 6 | 6 | 18,321 | 7:00 AM | 212 | 388 | 5.7 | 0.55 | 5:44 PM | 31 | 0.08 |
| 155 St (![C](/src/mta_od_data/bullets/C.svg)), Downtown | 2,207 | 3,230 | 1,895 | 313 | 0 | 0 | 11,214 | 7:00 AM | 250 | 713 | 3.1 | 0.35 | 8:53 AM | 40 | 0.06 |
| Cypress Av (![6](/src/mta_od_data/bullets/6.svg)), NB | 2,190 | 3,527 | 357 | 1,833 | 0 | 0 | 29,140 | 7:00 AM | 194 | 367 | 6.0 | 0.53 | 4:45 PM | 25 | 0.07 |
| 219 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 2,178 | 3,753 | 2,077 | 102 | 0 | 0 | 10,339 | 7:00 AM | 414 | 600 | 3.6 | 0.69 | 8:40 AM | 33 | 0.06 |
| Liberty Av (![C](/src/mta_od_data/bullets/C.svg)), Manhattan | 2,174 | 3,216 | 1,984 | 190 | 1 | 1 | 8,462 | 7:00 AM | 263 | 797 | 2.7 | 0.33 | 7:46 AM | 43 | 0.05 |
| 121 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Manhattan | 2,166 | 2,698 | 1,202 | 964 | 44 | 44 | 18,279 | 8:00 AM | 208 | 397 | 5.5 | 0.52 | 7:25 AM | 40 | 0.10 |
| 225 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 2,156 | 3,939 | 69 | 2,087 | 0 | 0 | 7,723 | 4:00 PM | 261 | 516 | 4.2 | 0.51 | 4:54 PM | 44 | 0.09 |
| Morris Park (![5](/src/mta_od_data/bullets/5.svg)), Eastchester | 2,146 | 2,690 | 78 | 2,068 | 0 | 0 | 10,714 | 6:00 PM | 310 | 621 | 3.5 | 0.50 | 5:55 PM | 78 | 0.13 |
| Avenue P (![F](/src/mta_od_data/bullets/F.svg)), SB | 2,143 | 2,775 | 322 | 1,821 | 0 | 0 | 7,999 | 5:00 PM | 285 | 634 | 3.4 | 0.45 | 6:15 PM | 46 | 0.07 |
| 155 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), Downtown | 2,133 | 3,772 | 1,466 | 667 | 0 | 0 | 41,692 | 8:00 AM | 255 | 1,320 | 1.6 | 0.19 | 7:39 AM | 35 | 0.03 |
| 86 St (![N](/src/mta_od_data/bullets/N.svg)), Manhattan | 2,128 | 2,517 | 1,872 | 256 | 2 | 1 | 4,472 | 7:00 AM | 290 | 542 | 3.9 | 0.53 | 8:45 AM | 36 | 0.07 |
| Avenue N (![F](/src/mta_od_data/bullets/F.svg)), SB | 2,126 | 3,103 | 308 | 1,818 | 0 | 0 | 9,512 | 5:00 PM | 257 | 682 | 3.1 | 0.38 | 6:13 PM | 42 | 0.06 |
| Liberty Av (![C](/src/mta_od_data/bullets/C.svg)), Outbound | 2,119 | 3,144 | 191 | 1,927 | 1 | 1 | 7,650 | 5:00 PM | 229 | 740 | 2.9 | 0.31 | 5:02 PM | 45 | 0.06 |
| Van Siclen Av (![3](/src/mta_od_data/bullets/3.svg)), Manhattan | 2,091 | 3,309 | 2,091 | 0 | 202 | 202 | 4,386 | 7:00 AM | 332 | 508 | 4.1 | 0.65 | 7:54 AM | 63 | 0.12 |
| 215 St (![1](/src/mta_od_data/bullets/1.svg)), The Bronx | 2,083 | 2,041 | 237 | 1,846 | 0 | 0 | 19,131 | 3:00 PM | 200 | 393 | 5.3 | 0.51 | 7:19 AM | 25 | 0.06 |
| 86 St (![N](/src/mta_od_data/bullets/N.svg)), Coney Island | 2,066 | 2,434 | 266 | 1,800 | 97 | 48 | 4,727 | 5:00 PM | 212 | 626 | 3.3 | 0.34 | 4:51 PM | 33 | 0.05 |
| Avenue X (![F](/src/mta_od_data/bullets/F.svg)), Coney Island | 2,060 | 2,702 | 325 | 1,735 | 0 | 0 | 3,972 | 5:00 PM | 225 | 653 | 3.2 | 0.35 | 6:07 PM | 50 | 0.08 |
| 155 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)), The Bronx | 2,050 | 3,639 | 668 | 1,382 | 0 | 0 | 39,079 | 3:00 PM | 180 | 1,305 | 1.6 | 0.14 | 4:56 PM | 30 | 0.02 |
| 111 St (![J](/src/mta_od_data/bullets/J.svg)), Jamaica | 2,049 | 1,286 | 1,097 | 951 | 6 | 6 | 18,141 | 7:00 AM | 205 | 382 | 5.4 | 0.54 | 6:42 AM | 26 | 0.07 |
| Nereid Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 2,048 | 3,513 | 4 | 2,044 | 9 | 4 | 3,037 | 5:00 PM | 253 | 603 | 3.4 | 0.42 | 5:35 PM | 43 | 0.07 |
| Burke Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 2,047 | 3,667 | 1,913 | 134 | 0 | 0 | 16,053 | 7:00 AM | 327 | 593 | 3.5 | 0.55 | 8:43 AM | 32 | 0.05 |
| 121 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)), Jamaica | 2,003 | 2,490 | 894 | 1,109 | 44 | 44 | 18,320 | 6:00 PM | 196 | 397 | 5.0 | 0.49 | 6:31 PM | 31 | 0.08 |
| 215 St (![1](/src/mta_od_data/bullets/1.svg)), Downtown | 1,982 | 1,937 | 1,795 | 187 | 0 | 0 | 19,650 | 7:00 AM | 299 | 447 | 4.4 | 0.67 | 7:10 AM | 19 | 0.04 |
| Shepherd Av (![C](/src/mta_od_data/bullets/C.svg)), Outbound | 1,953 | 3,169 | 186 | 1,766 | 1 | 1 | 4,102 | 5:00 PM | 232 | 431 | 4.5 | 0.54 | 3:44 PM | 43 | 0.10 |
| 219 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 1,943 | 3,341 | 91 | 1,852 | 0 | 0 | 9,719 | 5:00 PM | 228 | 520 | 3.7 | 0.44 | 5:31 PM | 40 | 0.08 |
| Bronx Park East (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), Manhattan | 1,933 | 2,885 | 1,665 | 268 | 0 | 0 | 23,968 | 7:00 AM | 341 | 634 | 3.0 | 0.54 | 8:49 AM | 31 | 0.05 |
| 155 St (![C](/src/mta_od_data/bullets/C.svg)), Uptown | 1,931 | 2,828 | 201 | 1,730 | 0 | 0 | 8,698 | 5:00 PM | 192 | 714 | 2.7 | 0.27 | 5:19 PM | 40 | 0.06 |
| Bushwick Av-Aberdeen St (![L](/src/mta_od_data/bullets/L.svg)), Outbound | 1,897 | 2,025 | 388 | 1,509 | 0 | 0 | 27,324 | 6:00 PM | 191 | 598 | 3.2 | 0.32 | 5:04 PM | 14 | 0.02 |
| Zerega Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 1,889 | 2,864 | 1,768 | 122 | 0 | 0 | 12,706 | 7:00 AM | 335 | 594 | 3.2 | 0.56 | 6:14 AM | 36 | 0.06 |
| Burke Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 1,867 | 3,327 | 92 | 1,775 | 0 | 0 | 14,832 | 6:00 PM | 227 | 527 | 3.5 | 0.43 | 4:50 PM | 37 | 0.07 |
| Van Siclen Av (![3](/src/mta_od_data/bullets/3.svg)), New Lots | 1,864 | 2,939 | 0 | 1,864 | 202 | 202 | 3,763 | 4:00 PM | 242 | 542 | 3.4 | 0.45 | 5:36 PM | 51 | 0.09 |
| Bronx Park East (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)), NB | 1,838 | 2,736 | 246 | 1,591 | 0 | 0 | 22,463 | 5:00 PM | 233 | 624 | 2.9 | 0.37 | 4:44 PM | 37 | 0.06 |
| 111 St (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 1,834 | 2,970 | 1,834 | 0 | 0 | 0 | 5,473 | 7:00 AM | 388 | 790 | 2.3 | 0.49 | 7:22 AM | 91 | 0.12 |
| Zerega Av (![6](/src/mta_od_data/bullets/6.svg)), Pelham Bay | 1,814 | 2,744 | 109 | 1,705 | 0 | 0 | 12,038 | 5:00 PM | 209 | 549 | 3.3 | 0.38 | 4:16 PM | 33 | 0.06 |
| Beach 67 St (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 1,785 | 3,782 | 1,595 | 189 | 0 | 0 | 7,022 | 7:00 AM | 229 | 672 | 2.7 | 0.34 | 6:29 AM | 48 | 0.07 |
| 111 St (![A](/src/mta_od_data/bullets/A.svg)), Ozone Park | 1,779 | 2,883 | 0 | 1,779 | 0 | 0 | 5,210 | 6:00 PM | 289 | 712 | 2.5 | 0.41 | 5:15 PM | 68 | 0.10 |
| Avenue U (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 1,767 | 2,197 | 1,430 | 337 | 0 | 0 | 7,160 | 7:00 AM | 248 | 705 | 2.5 | 0.35 | 8:24 AM | 36 | 0.05 |
| E 143 St-St Mary's St (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 1,751 | 1,303 | 1,413 | 338 | 0 | 0 | 32,156 | 8:00 AM | 224 | 520 | 3.4 | 0.43 | 7:43 AM | 24 | 0.05 |
| Middletown Rd (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 1,708 | 2,321 | 1,632 | 76 | 0 | 0 | 7,734 | 7:00 AM | 366 | 533 | 3.2 | 0.69 | 6:11 AM | 39 | 0.07 |
| Beach 67 St (![A](/src/mta_od_data/bullets/A.svg)), Far Rockaway | 1,678 | 3,532 | 160 | 1,517 | 0 | 0 | 6,076 | 5:00 PM | 198 | 638 | 2.6 | 0.31 | 5:35 PM | 50 | 0.08 |
| E 143 St-St Mary's St (![6](/src/mta_od_data/bullets/6.svg)), NB | 1,658 | 1,234 | 314 | 1,345 | 0 | 0 | 28,152 | 7:00 AM | 199 | 655 | 2.5 | 0.30 | 7:19 AM | 26 | 0.04 |
| W 8 St-NY Aquarium (![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Manhattan F | 1,657 | 2,131 | 1,552 | 105 | 937 | 937 | 3,948 | 6:00 PM | 177 | 716 | 2.3 | 0.25 | 6:48 PM | 54 | 0.07 |
| 55 St (![D](/src/mta_od_data/bullets/D.svg)), Manhattan | 1,608 | 2,320 | 1,118 | 490 | 0 | 0 | 26,317 | 8:00 AM | 185 | 686 | 2.3 | 0.27 | 8:33 AM | 17 | 0.02 |
| Avenue U (![F](/src/mta_od_data/bullets/F.svg)), Coney Island | 1,601 | 2,005 | 262 | 1,339 | 0 | 0 | 5,445 | 6:00 PM | 176 | 734 | 2.2 | 0.24 | 6:05 PM | 36 | 0.05 |
| Middletown Rd (![6](/src/mta_od_data/bullets/6.svg)), Pelham Bay | 1,596 | 2,163 | 61 | 1,535 | 0 | 0 | 7,257 | 5:00 PM | 215 | 593 | 2.7 | 0.36 | 5:21 PM | 34 | 0.06 |
| 55 St (![D](/src/mta_od_data/bullets/D.svg)), SB | 1,556 | 2,253 | 482 | 1,074 | 0 | 0 | 25,451 | 8:00 AM | 168 | 705 | 2.2 | 0.24 | 8:29 AM | 27 | 0.04 |
| 104 St (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 1,522 | 2,053 | 1,489 | 33 | 0 | 0 | 7,274 | 7:00 AM | 276 | 687 | 2.2 | 0.40 | 7:24 AM | 62 | 0.09 |
| 104 St (![A](/src/mta_od_data/bullets/A.svg)), Ozone Park | 1,462 | 1,973 | 36 | 1,426 | 0 | 0 | 6,953 | 5:00 PM | 213 | 650 | 2.2 | 0.33 | 5:13 PM | 54 | 0.08 |
| Whitlock Av (![6](/src/mta_od_data/bullets/6.svg)), Manhattan | 1,395 | 2,059 | 1,195 | 199 | 0 | 0 | 24,758 | 7:00 AM | 230 | 621 | 2.2 | 0.37 | 7:37 AM | 37 | 0.06 |
| Whitlock Av (![6](/src/mta_od_data/bullets/6.svg)), NB | 1,393 | 2,070 | 227 | 1,166 | 0 | 0 | 21,502 | 5:00 PM | 155 | 595 | 2.3 | 0.26 | 6:25 PM | 22 | 0.04 |
| Beach 60 St (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 1,300 | 3,416 | 1,127 | 173 | 0 | 0 | 6,084 | 7:00 AM | 173 | 667 | 1.9 | 0.26 | 6:28 AM | 36 | 0.05 |
| Avenue I (![F](/src/mta_od_data/bullets/F.svg)), SB | 1,296 | 2,170 | 362 | 934 | 0 | 0 | 11,560 | 7:00 AM | 143 | 718 | 1.8 | 0.20 | 7:49 AM | 21 | 0.03 |
| Avenue I (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 1,279 | 2,143 | 941 | 338 | 0 | 0 | 13,522 | 8:00 AM | 141 | 694 | 1.8 | 0.20 | 7:42 AM | 15 | 0.02 |
| W 8 St-NY Aquarium (![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg)), Coney Island F | 1,238 | 1,604 | 74 | 1,164 | 695 | 695 | 2,522 | 5:00 PM | 146 | 676 | 1.8 | 0.22 | 5:33 PM | 41 | 0.06 |
| Aqueduct Racetrack (![A](/src/mta_od_data/bullets/A.svg)) | 1,176 | 3,804 | 563 | 613 | 0 | 0 | 14,075 | 5:00 PM | 114 | 1,766 | 0.7 | 0.06 | 6:12 PM | 21 | 0.01 |
| Rockaway Park-Beach 116 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | 1,175 | 1,909 | 646 | 529 | 0 | 0 | 0 | 7:00 AM | 99 | 1,746 | 0.7 | 0.06 | 7:26 AM | 26 | 0.01 |
| Beach 60 St (![A](/src/mta_od_data/bullets/A.svg)), Far Rockaway | 1,173 | 3,065 | 145 | 1,028 | 0 | 0 | 5,209 | 6:00 PM | 124 | 576 | 2.0 | 0.21 | 5:38 PM | 34 | 0.06 |
| Beach 25 St (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 1,146 | 2,968 | 1,070 | 76 | 0 | 0 | 4,263 | 7:00 AM | 173 | 775 | 1.5 | 0.22 | 6:22 AM | 37 | 0.05 |
| Beach 25 St (![A](/src/mta_od_data/bullets/A.svg)), Far Rockaway | 1,035 | 2,678 | 68 | 967 | 0 | 0 | 3,544 | 6:00 PM | 121 | 853 | 1.2 | 0.14 | 5:44 PM | 32 | 0.04 |
| Cypress Hills (![J](/src/mta_od_data/bullets/J.svg)), Queens | 993 | 2,437 | 406 | 587 | 19 | 19 | 19,673 | 4:00 PM | 96 | 318 | 3.1 | 0.30 | 7:41 AM | 15 | 0.05 |
| Cypress Hills (![J](/src/mta_od_data/bullets/J.svg)), Manhattan | 971 | 2,381 | 594 | 377 | 19 | 19 | 20,111 | 7:00 AM | 127 | 321 | 3.0 | 0.40 | 7:39 AM | 21 | 0.06 |
| Bay Pkwy (![F](/src/mta_od_data/bullets/F.svg)), Manhattan | 957 | 1,395 | 769 | 188 | 0 | 0 | 13,091 | 7:00 AM | 152 | 644 | 1.5 | 0.24 | 7:56 AM | 18 | 0.03 |
| Bay Pkwy (![F](/src/mta_od_data/bullets/F.svg)), SB | 916 | 1,338 | 162 | 754 | 0 | 0 | 11,168 | 5:00 PM | 109 | 614 | 1.5 | 0.18 | 6:11 PM | 14 | 0.02 |
| Aqueduct-N Conduit Av (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 889 | 1,536 | 806 | 83 | 155 | 155 | 13,881 | 7:00 AM | 129 | 677 | 1.3 | 0.19 | 6:10 PM | 25 | 0.04 |
| Aqueduct-N Conduit Av (![A](/src/mta_od_data/bullets/A.svg)), Rockaways | 864 | 1,503 | 82 | 782 | 155 | 155 | 11,627 | 5:00 PM | 127 | 798 | 1.1 | 0.16 | 5:31 PM | 36 | 0.04 |
| Beach 90 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)), Rockaway Park | 750 | 1,789 | 16 | 735 | 0 | 0 | 1,088 | 5:00 PM | 87 | 795 | 0.9 | 0.11 | 5:07 PM | 21 | 0.03 |
| Beach 90 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)), Inbound | 635 | 1,517 | 612 | 23 | 0 | 0 | 1,213 | 7:00 AM | 89 | 718 | 0.9 | 0.12 | 6:42 AM | 25 | 0.04 |
| Beach 36 St (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 600 | 1,671 | 555 | 45 | 0 | 0 | 5,288 | 7:00 AM | 99 | 733 | 0.8 | 0.13 | 6:24 AM | 21 | 0.03 |
| Beach 44 St (![A](/src/mta_od_data/bullets/A.svg)), Manhattan | 567 | 1,216 | 490 | 77 | 0 | 0 | 5,767 | 7:00 AM | 80 | 691 | 0.8 | 0.12 | 6:26 AM | 17 | 0.02 |
| Beach 36 St (![A](/src/mta_od_data/bullets/A.svg)), Far Rockaway | 532 | 1,458 | 30 | 502 | 0 | 0 | 4,481 | 5:00 PM | 66 | 615 | 0.9 | 0.11 | 5:42 PM | 19 | 0.03 |
| Beach 44 St (![A](/src/mta_od_data/bullets/A.svg)), Far Rockaway | 496 | 1,063 | 63 | 433 | 0 | 0 | 4,921 | 6:00 PM | 53 | 623 | 0.8 | 0.08 | 5:41 PM | 14 | 0.02 |
| Beach 98 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)), Inbound | 373 | 793 | 360 | 14 | 0 | 0 | 876 | 7:00 AM | 45 | 466 | 0.8 | 0.10 | 6:41 AM | 13 | 0.03 |
| Beach 98 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)), Rockaway Park | 353 | 746 | 8 | 345 | 0 | 0 | 759 | 6:00 PM | 36 | 779 | 0.5 | 0.05 | 7:24 AM | 9 | 0.01 |
| Beach 105 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)), Inbound | 253 | 386 | 248 | 5 | 0 | 0 | 641 | 7:00 AM | 36 | 589 | 0.4 | 0.06 | 3:31 PM | 8 | 0.01 |
| Beach 105 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)), Rockaway Park | 238 | 361 | 0 | 238 | 0 | 0 | 529 | 5:00 PM | 25 | 632 | 0.4 | 0.04 | 8:14 AM | 8 | 0.01 |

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
