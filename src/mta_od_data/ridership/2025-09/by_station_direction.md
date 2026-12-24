# Ridership by Station Direction

This report counts the riders getting on and off trains at each station, separately for each direction.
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

Produced by `mta-od-data ridership --by station-direction --month 2025-09 --markdown-out src/mta_od_data/ridership/2025-09/by_station_direction.md`.

## Table

<details>
<summary>Table</summary>

| Station | Direction | On + Off, Sep 2025 | On + Off, 2019 | On, Sep 2025 | Off, Sep 2025 | Transfers On + Off, Sep 2025 | Riders Transferring, Sep 2025 | Staying On, Sep 2025 | Peak Hour | On + Off in Peak Hour, Sep 2025 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| Grand Central-42 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 184,170 | 241,276 | 81,016 | 103,154 | 99,252 | 76,584 | 133,761 | 5:00 PM | 20,150 |
| Times Sq-42 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 174,719 | 233,326 | 78,176 | 96,543 | 133,586 | 126,425 | 88,268 | 8:00 AM | 19,366 |
| Grand Central-42 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 170,050 | 223,926 | 92,408 | 77,642 | 84,357 | 68,501 | 143,594 | 8:00 AM | 18,801 |
| Times Sq-42 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 162,609 | 215,912 | 89,796 | 72,813 | 119,252 | 114,886 | 100,326 | 5:00 PM | 17,325 |
| Jackson Hts-Roosevelt Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 154,814 | 188,261 | 100,706 | 54,108 | 111,164 | 83,782 | 106,620 | 7:00 AM | 20,715 |
| Jackson Hts-Roosevelt Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 147,716 | 180,296 | 55,119 | 92,597 | 106,860 | 78,003 | 95,165 | 5:00 PM | 21,782 |
| 14 St-Union Sq (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 137,165 | 177,713 | 87,889 | 49,276 | 98,010 | 80,186 | 137,348 | 5:00 PM | 14,152 |
| 14 St-Union Sq (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 131,310 | 170,898 | 41,101 | 90,209 | 92,344 | 80,984 | 133,922 | 5:00 PM | 13,962 |
| Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 112,509 | 146,525 | 65,282 | 47,227 | 67,290 | 66,256 | 84,241 | 5:00 PM | 10,791 |
| 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 106,069 | 136,028 | 46,707 | 59,363 | 70,263 | 66,686 | 93,152 | 5:00 PM | 11,868 |
| Times Sq-42 St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 103,967 | 134,716 | 41,352 | 62,615 | 57,155 | 56,660 | 78,663 | 5:00 PM | 10,774 |
| 125 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 101,779 | 145,805 | 47,159 | 54,620 | 80,227 | 48,005 | 101,325 | 7:00 AM | 14,075 |
| 14 St-Union Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 99,682 | 127,793 | 58,314 | 41,368 | 66,883 | 61,914 | 82,558 | 8:00 AM | 11,065 |
| 96 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 96,891 | 129,193 | 52,585 | 44,306 | 66,040 | 36,610 | 93,037 | 8:00 AM | 12,088 |
| 14 St-Union Sq (![L](/src/mta_od_data/bullets/L.svg)) | West Side | 93,104 | 108,489 | 19,993 | 73,111 | 76,584 | 76,584 | 43,856 | 8:00 AM | 12,936 |
| 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Uptown | 92,914 | 130,805 | 51,157 | 41,757 | 47,318 | 42,722 | 121,210 | 5:00 PM | 9,272 |
| Jay St-MetroTech (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 92,901 | 124,147 | 47,104 | 45,797 | 64,284 | 45,102 | 100,234 | 8:00 AM | 12,351 |
| 42 St-PABT (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Downtown | 92,520 | 123,515 | 42,741 | 49,779 | 44,901 | 39,719 | 97,603 | 5:00 PM | 10,747 |
| 59 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 91,720 | 120,515 | 43,576 | 48,144 | 63,321 | 57,131 | 165,764 | 5:00 PM | 9,374 |
| 14 St-Union Sq (![L](/src/mta_od_data/bullets/L.svg)) | Brooklyn | 91,249 | 105,468 | 72,526 | 18,723 | 75,621 | 75,621 | 43,026 | 5:00 PM | 11,947 |
| 59 St-Columbus Circle (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Downtown | 86,785 | 115,120 | 49,565 | 37,219 | 46,859 | 33,758 | 115,587 | 5:00 PM | 8,338 |
| 34 St-Herald Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 85,500 | 118,646 | 40,023 | 45,477 | 43,086 | 41,332 | 101,256 | 5:00 PM | 7,883 |
| 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Downtown | 84,468 | 114,089 | 42,336 | 42,132 | 34,397 | 21,039 | 132,345 | 5:00 PM | 10,412 |
| 59 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 82,647 | 109,818 | 39,440 | 43,207 | 51,369 | 48,878 | 166,824 | 5:00 PM | 9,001 |
| 59 St-Columbus Circle (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Uptown | 82,626 | 110,809 | 35,948 | 46,678 | 41,641 | 29,788 | 108,752 | 8:00 AM | 6,823 |
| Grand Central-42 St (![7](/src/mta_od_data/bullets/7.svg)) | Queens | 82,165 | 101,222 | 40,929 | 41,236 | 47,133 | 47,133 | 56,742 | 5:00 PM | 10,738 |
| Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Uptown | 81,132 | 102,758 | 32,878 | 48,254 | 55,897 | 39,863 | 116,723 | 8:00 AM | 10,772 |
| W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Downtown | 80,655 | 102,375 | 38,266 | 42,389 | 53,723 | 44,737 | 115,784 | 5:00 PM | 10,856 |
| Jay St-MetroTech (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Outbound | 79,791 | 107,090 | 39,028 | 40,763 | 52,189 | 38,565 | 102,634 | 5:00 PM | 9,731 |
| Times Sq-42 St (![7](/src/mta_od_data/bullets/7.svg)) | Queens | 79,318 | 97,054 | 69,393 | 9,925 | 60,820 | 60,820 | 14,603 | 5:00 PM | 8,900 |
| Lexington Av/63 St (![M](/src/mta_od_data/bullets/M.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Downtown | 79,314 | 102,416 | 26,384 | 52,929 | 62,875 | 50,089 | 98,925 | 8:00 AM | 9,695 |
| 125 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | The Bronx | 78,735 | 113,297 | 43,594 | 35,141 | 57,924 | 36,854 | 104,970 | 5:00 PM | 9,206 |
| Atlantic Av (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 76,704 | 95,459 | 28,649 | 48,055 | 62,065 | 50,242 | 73,074 | 8:00 AM | 12,109 |
| 34 St-Herald Sq (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 74,873 | 105,821 | 42,618 | 32,255 | 28,055 | 28,038 | 117,267 | 5:00 PM | 8,908 |
| Lexington Av/63 St (![M](/src/mta_od_data/bullets/M.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Uptown & Queens | 73,240 | 95,699 | 51,989 | 21,252 | 53,716 | 46,944 | 100,953 | 5:00 PM | 9,727 |
| 34 St-Herald Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Downtown | 73,127 | 104,713 | 28,465 | 44,662 | 29,053 | 29,053 | 137,451 | 5:00 PM | 8,940 |
| 42 St-PABT (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Uptown | 72,742 | 96,326 | 40,056 | 32,687 | 28,163 | 26,917 | 101,958 | 5:00 PM | 7,817 |
| 34 St-Penn Station (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Uptown | 72,734 | 93,167 | 41,861 | 30,873 | 1,907 | 1,465 | 92,784 | 8:00 AM | 7,673 |
| 96 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 72,334 | 95,576 | 32,011 | 40,322 | 41,834 | 24,507 | 104,187 | 5:00 PM | 8,116 |
| 34 St-Penn Station (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Downtown | 71,860 | 91,681 | 32,094 | 39,767 | 1,023 | 1,023 | 100,577 | 5:00 PM | 8,446 |
| Grand Central-42 St (![7](/src/mta_od_data/bullets/7.svg)) | Hudson Yards | 70,655 | 86,498 | 34,351 | 36,304 | 41,134 | 41,134 | 52,958 | 8:00 AM | 9,632 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Downtown | 67,964 | 87,384 | 23,547 | 44,417 | 52,203 | 39,869 | 113,887 | 8:00 AM | 8,607 |
| 34 St-Penn Station (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 67,670 | 99,348 | 40,854 | 26,817 | 5,850 | 3,132 | 132,286 | 5:00 PM | 7,888 |
| Atlantic Av (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 67,559 | 83,628 | 41,670 | 25,889 | 51,643 | 38,729 | 76,327 | 5:00 PM | 8,101 |
| Times Sq-42 St (![7](/src/mta_od_data/bullets/7.svg)) | Hudson Yards | 67,360 | 80,761 | 10,483 | 56,877 | 51,315 | 51,304 | 14,730 | 8:00 AM | 7,651 |
| Atlantic Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 66,815 | 87,102 | 35,895 | 30,920 | 52,158 | 49,712 | 67,835 | 8:00 AM | 8,632 |
| 72 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 66,460 | 85,746 | 23,858 | 42,602 | 32,344 | 16,928 | 133,441 | 5:00 PM | 6,803 |
| 86 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 66,398 | 83,074 | 43,192 | 23,207 | 25,858 | 13,706 | 144,804 | 8:00 AM | 8,617 |
| 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Downtown | 65,942 | 86,702 | 36,687 | 29,256 | 27,664 | 27,664 | 145,426 | 5:00 PM | 8,287 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Outbound | 65,201 | 84,131 | 42,789 | 22,412 | 48,451 | 37,992 | 120,387 | 5:00 PM | 7,962 |
| 42 St-Bryant Pk (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Uptown | 64,549 | 85,267 | 31,386 | 33,163 | 26,682 | 26,682 | 139,204 | 8:00 AM | 6,088 |
| 14 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 63,896 | 83,195 | 38,874 | 25,022 | 45,862 | 37,314 | 109,099 | 5:00 PM | 7,052 |
| W 4 St-Wash Sq (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Uptown | 63,587 | 81,439 | 36,690 | 26,897 | 38,067 | 36,782 | 122,704 | 8:00 AM | 6,919 |
| 86 St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 62,922 | 77,682 | 20,836 | 42,086 | 21,220 | 11,387 | 137,261 | 5:00 PM | 7,015 |
| 34 St-Penn Station (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 62,319 | 92,016 | 25,215 | 37,104 | 414 | 414 | 129,340 | 8:00 AM | 6,990 |
| 74 St-Broadway (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 60,836 | 69,406 | 12,128 | 48,709 | 51,919 | 51,919 | 59,323 | 7:00 AM | 6,420 |
| Fulton St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Downtown | 60,407 | 84,080 | 10,522 | 49,885 | 26,172 | 26,172 | 61,371 | 8:00 AM | 6,252 |
| 74 St-Broadway (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 58,401 | 67,113 | 43,906 | 14,495 | 48,744 | 48,695 | 74,808 | 5:00 PM | 7,317 |
| 51 St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 57,039 | 76,736 | 34,467 | 22,572 | 29,428 | 29,428 | 56,406 | 8:00 AM | 5,798 |
| 47-50 Sts-Rockefeller Ctr (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Uptown | 56,749 | 77,372 | 26,991 | 29,758 | 7,681 | 7,681 | 140,832 | 8:00 AM | 6,663 |
| Lexington Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Downtown | 56,189 | 74,677 | 18,249 | 37,939 | 31,632 | 31,632 | 88,052 | 8:00 AM | 7,413 |
| 51 St (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 56,130 | 75,568 | 25,692 | 30,438 | 28,857 | 28,857 | 60,686 | 8:00 AM | 5,922 |
| Chambers St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 55,976 | 73,879 | 30,625 | 25,351 | 38,161 | 21,353 | 83,963 | 5:00 PM | 7,363 |
| Fulton St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Uptown | 55,784 | 77,456 | 45,564 | 10,220 | 20,711 | 20,711 | 73,714 | 5:00 PM | 6,816 |
| W 4 St-Wash Sq (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Uptown | 55,250 | 72,415 | 26,189 | 29,061 | 38,467 | 36,862 | 75,874 | 8:00 AM | 5,271 |
| Flushing-Main St (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 54,030 | 63,649 | 54,030 | 0 | 0 | 0 | 0 | 8:00 AM | 5,907 |
| 14 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 53,346 | 69,502 | 20,692 | 32,653 | 35,138 | 28,855 | 109,523 | 8:00 AM | 5,427 |
| DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 53,202 | 67,820 | 28,418 | 24,783 | 32,739 | 17,556 | 97,766 | 8:00 AM | 8,591 |
| Fulton St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 52,753 | 73,850 | 18,982 | 33,771 | 29,816 | 29,816 | 62,934 | 8:00 AM | 6,788 |
| Flushing-Main St (![7](/src/mta_od_data/bullets/7.svg)) | Last Stop | 52,336 | 61,685 | 0 | 52,336 | 0 | 0 | 0 | 5:00 PM | 5,805 |
| W 4 St-Wash Sq (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Downtown | 52,012 | 66,596 | 23,491 | 28,520 | 35,022 | 34,924 | 81,430 | 5:00 PM | 5,807 |
| Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 51,885 | 66,460 | 16,252 | 35,633 | 35,718 | 34,920 | 51,554 | 8:00 AM | 6,972 |
| 14 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Downtown | 51,647 | 62,063 | 15,613 | 36,035 | 23,506 | 22,486 | 94,338 | 5:00 PM | 5,414 |
| DeKalb Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 51,618 | 65,822 | 23,900 | 27,718 | 30,597 | 16,485 | 95,715 | 6:00 PM | 6,574 |
| Queensboro Plaza (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 51,542 | 60,735 | 18,953 | 32,589 | 44,017 | 37,340 | 66,606 | 8:00 AM | 5,725 |
| Fulton St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Brooklyn | 50,776 | 71,022 | 33,152 | 17,624 | 26,821 | 26,821 | 62,207 | 5:00 PM | 6,624 |
| Lexington Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Queens | 50,618 | 67,839 | 30,869 | 19,749 | 26,343 | 26,343 | 82,872 | 5:00 PM | 6,101 |
| 72 St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 50,314 | 64,302 | 33,996 | 16,318 | 16,231 | 8,872 | 142,008 | 8:00 AM | 6,546 |
| Atlantic Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Outbound | 50,269 | 65,728 | 27,827 | 22,442 | 36,703 | 36,703 | 63,908 | 5:00 PM | 6,333 |
| Chambers St (![1](/src/mta_od_data/bullets/1.svg) ![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 50,033 | 66,395 | 21,798 | 28,235 | 32,038 | 18,291 | 80,613 | 8:00 AM | 7,877 |
| Broadway-Lafayette St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Downtown | 49,141 | 60,138 | 30,571 | 18,570 | 23,492 | 23,390 | 135,479 | 5:00 PM | 5,652 |
| Hoyt-Schermerhorn Sts (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Queens | 48,318 | 60,001 | 16,928 | 31,390 | 36,795 | 30,926 | 94,837 | 5:00 PM | 5,152 |
| 14 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Uptown | 46,713 | 55,810 | 33,166 | 13,547 | 19,706 | 19,363 | 88,517 | 5:00 PM | 4,642 |
| Lexington Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Queens | 46,029 | 58,449 | 33,016 | 13,014 | 31,098 | 31,098 | 41,601 | 5:00 PM | 6,372 |
| Hoyt-Schermerhorn Sts (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Westbound | 45,556 | 56,618 | 29,857 | 15,699 | 34,978 | 30,017 | 98,782 | 8:00 AM | 5,127 |
| 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 44,947 | 57,456 | 22,052 | 22,895 | 15,876 | 9,306 | 102,522 | 8:00 AM | 4,932 |
| 59 St-Columbus Circle (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 42,895 | 56,795 | 21,177 | 21,718 | 20,470 | 20,470 | 57,141 | 5:00 PM | 4,013 |
| Franklin Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 41,701 | 55,964 | 21,864 | 19,837 | 28,156 | 17,550 | 68,582 | 8:00 AM | 6,825 |
| Forest Hills-71 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 41,586 | 54,466 | 31,237 | 10,348 | 16,299 | 9,848 | 88,790 | 8:00 AM | 5,268 |
| 59 St-Columbus Circle (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 41,542 | 54,985 | 18,864 | 22,678 | 15,752 | 15,752 | 63,421 | 5:00 PM | 4,140 |
| 125 St (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Uptown | 40,115 | 55,988 | 15,407 | 24,707 | 17,404 | 9,556 | 87,665 | 5:00 PM | 4,528 |
| 57 St-7 Av (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 39,759 | 50,795 | 19,234 | 20,525 | 8,000 | 5,368 | 91,847 | 5:00 PM | 4,660 |
| Forest Hills-71 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 39,056 | 51,141 | 9,144 | 29,913 | 14,132 | 8,764 | 80,299 | 5:00 PM | 4,583 |
| 36 St (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 39,019 | 45,593 | 23,377 | 15,643 | 24,855 | 13,386 | 90,158 | 8:00 AM | 4,763 |
| Queens Plaza (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 38,944 | 46,284 | 22,574 | 16,369 | 22,900 | 11,735 | 124,661 | 8:00 AM | 6,494 |
| 6 Av (![L](/src/mta_od_data/bullets/L.svg)) | West Side | 37,110 | 44,065 | 4,835 | 32,276 | 26,445 | 26,445 | 31,574 | 8:00 AM | 3,948 |
| 8 Av (![L](/src/mta_od_data/bullets/L.svg)) | Last Stop | 36,408 | 41,933 | 0 | 36,408 | 20,635 | 20,635 | 0 | 8:00 AM | 3,729 |
| Sutphin Blvd-Archer Av-JFK (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Jamaica | 35,877 | 41,143 | 2,957 | 32,920 | 14,160 | 11,296 | 25,805 | 5:00 PM | 4,471 |
| Sutphin Blvd-Archer Av-JFK (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 35,631 | 38,455 | 35,546 | 85 | 8,432 | 8,432 | 31,049 | 7:00 AM | 3,317 |
| 6 Av (![L](/src/mta_od_data/bullets/L.svg)) | Brooklyn | 35,568 | 41,885 | 31,208 | 4,360 | 24,872 | 24,872 | 30,541 | 5:00 PM | 4,504 |
| Brooklyn Bridge-City Hall (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 35,205 | 49,785 | 26,573 | 8,632 | 12,864 | 8,517 | 110,645 | 5:00 PM | 3,745 |
| Queensboro Plaza (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Manhattan | 35,128 | 41,618 | 22,631 | 12,497 | 29,823 | 29,823 | 38,548 | 8:00 AM | 4,962 |
| 8 Av (![L](/src/mta_od_data/bullets/L.svg)) | Brooklyn | 34,901 | 40,202 | 34,901 | 0 | 19,774 | 19,774 | 0 | 5:00 PM | 4,454 |
| Franklin Av (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Outbound | 33,847 | 45,504 | 14,990 | 18,857 | 20,032 | 13,301 | 64,148 | 6:00 PM | 3,978 |
| Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 33,825 | 44,489 | 13,838 | 19,987 | 26,059 | 26,059 | 63,628 | 8:00 AM | 4,226 |
| 125 St (![A](/src/mta_od_data/bullets/A.svg) ![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Downtown | 33,500 | 47,017 | 21,538 | 11,962 | 11,331 | 6,520 | 99,507 | 8:00 AM | 4,406 |
| Kew Gardens-Union Tpke (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 33,398 | 46,000 | 23,756 | 9,642 | 13,153 | 7,283 | 73,370 | 8:00 AM | 4,960 |
| Queensboro Plaza (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 33,388 | 39,547 | 21,696 | 11,692 | 24,824 | 24,824 | 81,343 | 5:00 PM | 4,595 |
| 149 St-Hostos (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 32,874 | 48,953 | 16,709 | 16,166 | 28,135 | 21,635 | 51,715 | 5:00 PM | 3,830 |
| Bedford Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 32,808 | 29,588 | 24,867 | 7,941 | 0 | 0 | 85,637 | 8:00 AM | 4,520 |
| Bleecker St (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 32,634 | 40,833 | 27,539 | 5,095 | 19,594 | 19,594 | 24,186 | 8:00 AM | 3,020 |
| Bedford Av (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 32,106 | 29,082 | 6,897 | 25,209 | 0 | 0 | 82,766 | 6:00 PM | 4,143 |
| 36 St (![D](/src/mta_od_data/bullets/D.svg) ![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 31,629 | 36,637 | 11,867 | 19,762 | 17,551 | 9,734 | 89,460 | 5:00 PM | 4,229 |
| Broadway Junction (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 31,622 | 43,524 | 21,698 | 9,924 | 27,833 | 26,273 | 39,748 | 7:00 AM | 4,655 |
| 50 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Downtown | 31,457 | 37,854 | 13,813 | 17,644 | 10,970 | 8,567 | 71,028 | 8:00 AM | 2,784 |
| Grand Central-42 St (![S](/src/mta_od_data/bullets/S.svg)) | Times Square | 31,420 | 42,103 | 31,420 | 0 | 9,947 | 9,947 | 0 | 5:00 PM | 4,186 |
| Times Sq-42 St (![S](/src/mta_od_data/bullets/S.svg)) | Last Stop | 31,420 | 42,103 | 0 | 31,420 | 22,149 | 22,149 | 0 | 5:00 PM | 4,400 |
| Court Sq (![G](/src/mta_od_data/bullets/G.svg)) | Brooklyn | 31,375 | 36,108 | 31,375 | 0 | 27,958 | 27,958 | 0 | 6:00 PM | 3,133 |
| 14 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Uptown | 31,276 | 38,892 | 15,242 | 16,034 | 18,655 | 18,655 | 60,822 | 8:00 AM | 2,831 |
| Broadway Junction (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 31,251 | 42,714 | 9,196 | 22,054 | 27,608 | 26,254 | 37,050 | 5:00 PM | 3,885 |
| Jamaica Center (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 31,134 | 44,290 | 31,134 | 0 | 5,001 | 5,001 | 0 | 7:00 AM | 3,837 |
| Atlantic Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 31,082 | 40,557 | 15,153 | 15,929 | 20,494 | 20,494 | 65,445 | 5:00 PM | 3,986 |
| Bleecker St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 31,077 | 38,243 | 4,626 | 26,451 | 18,177 | 18,177 | 19,251 | 5:00 PM | 3,540 |
| Queensboro Plaza (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Astoria | 31,075 | 36,690 | 11,965 | 19,110 | 25,972 | 25,818 | 37,863 | 5:00 PM | 4,141 |
| Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Downtown | 30,887 | 40,118 | 11,673 | 19,214 | 7,882 | 7,882 | 83,007 | 5:00 PM | 3,439 |
| Court Sq (![G](/src/mta_od_data/bullets/G.svg)) | Last Stop | 30,881 | 35,611 | 0 | 30,881 | 27,232 | 27,232 | 0 | 8:00 AM | 3,293 |
| Canal St (![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Uptown | 30,622 | 39,527 | 17,548 | 13,074 | 8,722 | 8,539 | 72,854 | 9:00 AM | 2,795 |
| Crown Hts-Utica Av (![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 30,526 | 42,873 | 23,852 | 6,674 | 10,672 | 5,406 | 15,140 | 7:00 AM | 4,446 |
| 59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 29,759 | 34,532 | 17,032 | 12,727 | 18,040 | 10,809 | 45,494 | 7:00 AM | 4,439 |
| Court Sq-23 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Outbound | 29,539 | 35,648 | 11,943 | 17,596 | 16,884 | 16,884 | 96,144 | 5:00 PM | 4,245 |
| Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 29,301 | 38,218 | 7,521 | 21,779 | 21,513 | 21,513 | 14,800 | 8:00 AM | 3,798 |
| Court Sq-23 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 29,250 | 35,231 | 17,007 | 12,243 | 16,360 | 16,360 | 108,984 | 8:00 AM | 4,224 |
| Lorimer St (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 29,196 | 31,877 | 18,915 | 10,281 | 18,369 | 18,369 | 74,663 | 8:00 AM | 3,901 |
| Brooklyn Bridge-City Hall (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg) ![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 29,117 | 41,459 | 6,309 | 22,808 | 7,900 | 5,646 | 104,947 | 8:00 AM | 3,232 |
| Lorimer St (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 29,014 | 31,689 | 10,764 | 18,250 | 17,633 | 17,633 | 71,414 | 5:00 PM | 3,609 |
| Jamaica Center (![E](/src/mta_od_data/bullets/E.svg) ![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Last Stop | 28,762 | 40,878 | 0 | 28,762 | 5,001 | 5,001 | 0 | 6:00 PM | 2,916 |
| 5 Av (![7](/src/mta_od_data/bullets/7.svg)) | Queens | 28,500 | 35,699 | 21,241 | 7,259 | 13,543 | 13,543 | 76,737 | 5:00 PM | 3,808 |
| 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) | Uptown | 28,346 | 35,274 | 742 | 27,604 | 537 | 537 | 36,691 | 8:00 AM | 3,274 |
| 72 St (![Q](/src/mta_od_data/bullets/Q.svg)) | Downtown | 28,336 | 35,253 | 27,462 | 875 | 537 | 537 | 37,483 | 5:00 PM | 3,487 |
| 161 St-Yankee Stadium (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 28,031 | 39,621 | 7,279 | 20,751 | 13,923 | 13,923 | 43,029 | 6:00 PM | 3,552 |
| 145 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Downtown | 27,498 | 39,916 | 13,363 | 14,134 | 17,625 | 15,196 | 37,555 | 8:00 AM | 4,052 |
| 168 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 26,867 | 34,094 | 22,718 | 4,149 | 13,581 | 12,296 | 27,898 | 8:00 AM | 2,556 |
| 50 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Uptown | 26,454 | 31,326 | 15,053 | 11,401 | 6,164 | 6,164 | 84,668 | 6:00 PM | 2,435 |
| 1 Av (![L](/src/mta_od_data/bullets/L.svg)) | Brooklyn | 26,339 | 22,041 | 9,209 | 17,130 | 0 | 0 | 98,766 | 5:00 PM | 2,991 |
| Delancey St-Essex St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Inbound | 26,249 | 32,455 | 11,974 | 14,275 | 12,467 | 12,123 | 37,374 | 5:00 PM | 2,751 |
| Junction Blvd (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 26,235 | 26,712 | 21,674 | 4,561 | 2,758 | 1,745 | 83,337 | 7:00 AM | 4,275 |
| Myrtle-Wyckoff Avs (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 26,165 | 28,978 | 21,060 | 5,105 | 8,943 | 8,943 | 32,407 | 8:00 AM | 3,279 |
| 14 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Downtown | 26,111 | 32,418 | 11,646 | 14,466 | 13,091 | 13,091 | 63,102 | 5:00 PM | 3,195 |
| Jay St-MetroTech (![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 25,894 | 33,862 | 19,590 | 6,303 | 19,286 | 19,286 | 13,700 | 5:00 PM | 3,345 |
| Mets-Willets Point (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 25,832 | 25,516 | 7,612 | 18,220 | 13,938 | 7,183 | 44,725 | 2:00 PM | 3,803 |
| Queens Plaza (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 25,737 | 29,391 | 9,731 | 16,006 | 9,720 | 5,145 | 109,725 | 5:00 PM | 3,336 |
| Court Sq (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 25,736 | 29,091 | 15,895 | 9,841 | 17,227 | 17,227 | 77,139 | 5:00 PM | 3,213 |
| Fulton St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 25,698 | 36,311 | 16,923 | 8,776 | 10,527 | 10,527 | 49,544 | 8:00 AM | 2,554 |
| 23 St-Baruch College (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 25,601 | 36,464 | 14,801 | 10,800 | 0 | 0 | 54,379 | 5:00 PM | 2,650 |
| Broadway Junction (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 25,512 | 33,658 | 15,472 | 10,040 | 23,524 | 23,524 | 14,641 | 7:00 AM | 3,042 |
| 77 St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 25,412 | 29,654 | 19,828 | 5,584 | 24 | 24 | 58,277 | 8:00 AM | 2,835 |
| Chambers St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Brooklyn | 25,287 | 37,678 | 11,323 | 13,964 | 5,519 | 5,519 | 68,507 | 5:00 PM | 3,280 |
| Myrtle-Wyckoff Avs (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 25,273 | 28,071 | 5,130 | 20,143 | 8,978 | 8,978 | 29,866 | 5:00 PM | 2,831 |
| 34 St-Hudson Yards (![7](/src/mta_od_data/bullets/7.svg)) | Queens | 25,213 | 21,343 | 0 | 25,213 | 0 | 0 | 0 | 8:00 AM | 4,045 |
| 23 St-Baruch College (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 25,075 | 35,768 | 10,308 | 14,767 | 0 | 0 | 61,388 | 8:00 AM | 2,622 |
| 161 St-Yankee Stadium (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 25,059 | 35,111 | 17,916 | 7,144 | 11,795 | 11,795 | 46,555 | 7:00 AM | 2,051 |
| Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 25,000 | 32,527 | 17,498 | 7,501 | 7,519 | 3,875 | 27,018 | 7:00 AM | 3,525 |
| 23 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Uptown | 24,983 | 33,308 | 14,674 | 10,308 | 0 | 0 | 65,756 | 8:00 AM | 3,161 |
| Chambers St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 24,968 | 37,503 | 13,551 | 11,417 | 2,932 | 2,932 | 70,499 | 8:00 AM | 2,905 |
| Court Sq (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 24,897 | 27,865 | 9,071 | 15,826 | 16,807 | 16,807 | 69,734 | 8:00 AM | 3,270 |
| 5 Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Queens | 24,730 | 40,996 | 9,442 | 15,288 | 8,057 | 4,100 | 93,179 | 8:00 AM | 3,154 |
| 5 Av (![7](/src/mta_od_data/bullets/7.svg)) | Hudson Yards | 24,557 | 30,407 | 4,427 | 20,130 | 11,916 | 11,916 | 67,180 | 8:00 AM | 3,280 |
| 145 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 24,533 | 34,631 | 14,154 | 10,380 | 14,617 | 13,587 | 44,160 | 7:00 AM | 2,683 |
| 34 St-Hudson Yards (![7](/src/mta_od_data/bullets/7.svg)) | Last Stop | 24,527 | 20,754 | 24,527 | 0 | 0 | 0 | 0 | 5:00 PM | 4,536 |
| Junction Blvd (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 24,507 | 24,540 | 4,098 | 20,410 | 1,356 | 1,044 | 80,926 | 5:00 PM | 3,362 |
| 68 St-Hunter College (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 24,388 | 29,780 | 18,028 | 6,360 | 119 | 119 | 71,746 | 5:00 PM | 2,492 |
| Delancey St-Essex St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Brooklyn | 24,118 | 30,430 | 14,319 | 9,799 | 13,269 | 13,248 | 39,634 | 5:00 PM | 2,920 |
| 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 24,065 | 25,894 | 8,211 | 15,854 | 91 | 91 | 49,207 | 5:00 PM | 2,415 |
| 33 St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 24,064 | 33,743 | 9,939 | 14,125 | 0 | 0 | 69,442 | 8:00 AM | 2,794 |
| 1 Av (![L](/src/mta_od_data/bullets/L.svg)) | West Side | 24,048 | 20,196 | 15,700 | 8,349 | 0 | 0 | 102,155 | 8:00 AM | 3,169 |
| 49 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 24,023 | 25,847 | 15,458 | 8,564 | 91 | 91 | 60,680 | 5:00 PM | 2,549 |
| 23 St (![F](/src/mta_od_data/bullets/F.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Downtown | 23,957 | 31,796 | 9,517 | 14,440 | 0 | 0 | 68,051 | 5:00 PM | 3,115 |
| Broadway Junction (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 23,876 | 32,328 | 7,645 | 16,232 | 22,739 | 22,739 | 11,603 | 7:00 AM | 2,683 |
| 77 St (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 23,698 | 27,619 | 4,760 | 18,938 | 24 | 24 | 56,651 | 8:00 AM | 2,549 |
| 168 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 23,680 | 29,957 | 3,911 | 19,769 | 10,724 | 10,600 | 27,601 | 8:00 AM | 2,094 |
| 33 St (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 23,544 | 33,064 | 13,945 | 9,598 | 0 | 0 | 62,913 | 5:00 PM | 2,708 |
| 68 St-Hunter College (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 23,538 | 28,668 | 5,399 | 18,139 | 119 | 119 | 70,190 | 8:00 AM | 2,783 |
| Nevins St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Outbound | 23,515 | 31,594 | 10,919 | 12,597 | 15,307 | 7,795 | 75,432 | 6:00 PM | 2,855 |
| Broadway Junction (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 23,501 | 31,075 | 9,710 | 13,790 | 21,594 | 21,565 | 13,921 | 5:00 PM | 2,424 |
| 149 St-Hostos (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 23,307 | 34,693 | 10,335 | 12,972 | 18,510 | 18,217 | 60,209 | 8:00 AM | 2,154 |
| Metropolitan Av (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 23,091 | 25,455 | 11,094 | 11,996 | 18,205 | 18,205 | 21,420 | 8:00 AM | 2,154 |
| 161 St-Yankee Stadium (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Northbound | 23,063 | 33,489 | 8,071 | 14,992 | 13,691 | 13,691 | 24,756 | 5:00 PM | 2,487 |
| Park Pl (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Brooklyn | 22,931 | 33,422 | 6,065 | 16,866 | 6,333 | 6,333 | 54,873 | 8:00 AM | 2,666 |
| Fulton St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Brooklyn | 22,645 | 32,462 | 8,063 | 14,582 | 6,322 | 6,322 | 46,355 | 5:00 PM | 2,241 |
| Metropolitan Av (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 22,615 | 24,939 | 10,883 | 11,731 | 17,797 | 17,797 | 20,488 | 6:00 PM | 2,261 |
| 50 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 22,535 | 29,751 | 9,820 | 12,715 | 0 | 0 | 76,279 | 5:00 PM | 2,371 |
| Delancey St-Essex St (![F](/src/mta_od_data/bullets/F.svg)) | Brooklyn | 22,429 | 26,512 | 7,696 | 14,733 | 7,642 | 7,642 | 55,704 | 5:00 PM | 2,456 |
| Kings Hwy (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 22,287 | 28,807 | 5,987 | 16,299 | 4,673 | 2,452 | 26,932 | 5:00 PM | 2,680 |
| 161 St-Yankee Stadium (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 22,284 | 31,975 | 15,971 | 6,312 | 12,027 | 12,027 | 26,388 | 8:00 AM | 1,861 |
| 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) | Downtown | 22,183 | 28,997 | 22,183 | 0 | 24 | 24 | 16,174 | 8:00 AM | 3,652 |
| Myrtle Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Outbound | 22,101 | 29,175 | 12,531 | 9,570 | 10,893 | 10,313 | 33,854 | 8:00 AM | 2,750 |
| Broadway Junction (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Outbound | 21,919 | 29,842 | 15,288 | 6,631 | 20,874 | 20,863 | 11,689 | 5:00 PM | 2,591 |
| 3 Av-149 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 21,907 | 32,574 | 15,798 | 6,109 | 5,955 | 3,023 | 57,382 | 7:00 AM | 4,203 |
| Kew Gardens-Union Tpke (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Jamaica | 21,848 | 31,012 | 3,913 | 17,935 | 2,490 | 1,951 | 69,458 | 4:00 PM | 2,606 |
| 86 St (![Q](/src/mta_od_data/bullets/Q.svg)) | Uptown | 21,732 | 28,416 | 0 | 21,732 | 24 | 24 | 15,702 | 5:00 PM | 2,626 |
| Delancey St-Essex St (![F](/src/mta_od_data/bullets/F.svg)) | Uptown | 21,590 | 25,242 | 12,572 | 9,018 | 6,823 | 6,823 | 55,690 | 6:00 PM | 1,785 |
| Crown Hts-Utica Av (![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg)) | Outbound | 21,545 | 30,161 | 3,623 | 17,921 | 4,865 | 2,503 | 15,067 | 4:00 PM | 2,930 |
| Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Brooklyn | 21,518 | 28,171 | 7,794 | 13,724 | 0 | 0 | 51,644 | 5:00 PM | 2,250 |
| Grand St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Uptown | 21,166 | 27,714 | 13,130 | 8,037 | 357 | 178 | 52,280 | 8:00 AM | 2,090 |
| Coney Island-Stillwell Av (![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 21,164 | 25,327 | 21,164 | 0 | 8,679 | 8,679 | 0 | 8:00 AM | 2,041 |
| Bowling Green (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Uptown | 21,018 | 32,935 | 15,760 | 5,258 | 124 | 62 | 57,274 | 5:00 PM | 2,658 |
| 50 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 20,711 | 27,579 | 11,557 | 9,154 | 0 | 0 | 69,164 | 5:00 PM | 2,480 |
| 59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 20,644 | 23,178 | 8,379 | 12,265 | 9,317 | 6,447 | 47,518 | 6:00 PM | 3,050 |
| 149 St-Hostos (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 20,576 | 30,539 | 9,301 | 11,275 | 15,263 | 15,263 | 53,196 | 8:00 AM | 1,784 |
| Bowling Green (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Downtown | 20,518 | 32,203 | 4,833 | 15,684 | 0 | 0 | 44,985 | 8:00 AM | 2,495 |
| Myrtle Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 20,379 | 26,978 | 8,889 | 11,490 | 10,611 | 10,172 | 33,860 | 8:00 AM | 3,072 |
| Canal St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Uptown | 20,116 | 29,661 | 12,705 | 7,410 | 3,838 | 1,951 | 86,446 | 5:00 PM | 2,257 |
| Coney Island-Stillwell Av (![D](/src/mta_od_data/bullets/D.svg) ![F](/src/mta_od_data/bullets/F.svg) ![N](/src/mta_od_data/bullets/N.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Last Stop | 20,107 | 24,124 | 0 | 20,107 | 8,679 | 8,679 | 0 | 5:00 PM | 1,810 |
| Park Pl (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 20,012 | 29,418 | 15,347 | 4,665 | 3,343 | 3,343 | 61,801 | 5:00 PM | 2,688 |
| 23 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Downtown | 19,454 | 27,398 | 8,578 | 10,876 | 24 | 24 | 59,468 | 5:00 PM | 1,920 |
| 23 St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Uptown | 19,230 | 27,082 | 10,602 | 8,627 | 24 | 24 | 63,503 | 8:00 AM | 1,853 |
| Grand Central-42 St (![S](/src/mta_od_data/bullets/S.svg)) | Last Stop | 19,165 | 25,748 | 0 | 19,165 | 6,902 | 6,902 | 0 | 9:00 AM | 2,492 |
| Times Sq-42 St (![S](/src/mta_od_data/bullets/S.svg)) | Grand Central | 19,165 | 25,748 | 19,165 | 0 | 10,706 | 10,706 | 0 | 9:00 AM | 2,668 |
| Canal St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Downtown | 18,990 | 28,044 | 6,322 | 12,668 | 2,247 | 1,156 | 85,480 | 5:00 PM | 2,055 |
| 103 St-Corona Plaza (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 18,848 | 20,714 | 17,079 | 1,769 | 0 | 0 | 59,665 | 7:00 AM | 2,778 |
| 149 St-Hostos (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 18,622 | 27,640 | 11,418 | 7,203 | 13,489 | 13,489 | 52,362 | 4:00 PM | 1,996 |
| 4 Av-9 St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Northbound | 18,615 | 22,461 | 13,025 | 5,590 | 12,600 | 12,600 | 34,828 | 8:00 AM | 2,134 |
| 4 Av-9 St (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 18,538 | 22,477 | 8,539 | 9,999 | 13,212 | 13,212 | 35,112 | 7:00 AM | 2,012 |
| Borough Hall (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 18,533 | 27,715 | 9,763 | 8,770 | 3,210 | 3,210 | 52,769 | 8:00 AM | 2,924 |
| 61 St-Woodside (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 18,210 | 22,872 | 12,312 | 5,898 | 2,485 | 2,485 | 79,749 | 8:00 AM | 2,274 |
| 66 St-Lincoln Center (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 18,145 | 25,731 | 12,546 | 5,599 | 3 | 3 | 66,313 | 3:00 PM | 1,910 |
| 61 St-Woodside (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 18,137 | 22,750 | 6,003 | 12,135 | 2,485 | 2,485 | 83,264 | 5:00 PM | 1,853 |
| E 180 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 18,108 | 25,669 | 11,351 | 6,757 | 11,274 | 6,011 | 32,265 | 7:00 AM | 3,493 |
| Nostrand Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 17,922 | 22,969 | 4,192 | 13,730 | 2,478 | 1,702 | 71,762 | 6:00 PM | 2,176 |
| 23 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 17,873 | 27,405 | 10,401 | 7,472 | 0 | 0 | 35,339 | 5:00 PM | 2,090 |
| Utica Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 17,847 | 24,810 | 13,395 | 4,452 | 4,888 | 2,865 | 62,028 | 8:00 AM | 2,980 |
| 28 St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 17,548 | 21,659 | 7,161 | 10,387 | 0 | 0 | 68,994 | 8:00 AM | 1,914 |
| 28 St (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 17,485 | 21,589 | 10,408 | 7,077 | 0 | 0 | 62,103 | 5:00 PM | 1,957 |
| 168 St-Washington Hts (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 17,423 | 22,800 | 8,249 | 9,174 | 10,895 | 10,895 | 29,032 | 7:00 AM | 1,600 |
| Wall St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Brooklyn | 17,355 | 28,478 | 3,558 | 13,796 | 0 | 0 | 40,622 | 8:00 AM | 2,298 |
| 90 St-Elmhurst Av (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 17,286 | 18,625 | 13,977 | 3,309 | 6 | 6 | 87,506 | 7:00 AM | 2,197 |
| 66 St-Lincoln Center (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 17,273 | 24,477 | 4,952 | 12,321 | 3 | 3 | 69,964 | 8:00 AM | 1,658 |
| Wall St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 16,923 | 27,709 | 13,192 | 3,731 | 0 | 0 | 45,127 | 5:00 PM | 2,451 |
| 5 Av/53 St (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Downtown | 16,768 | 30,563 | 10,849 | 5,919 | 144 | 144 | 100,382 | 5:00 PM | 2,953 |
| Vernon Blvd-Jackson Av (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 16,768 | 18,015 | 12,605 | 4,162 | 8 | 8 | 76,657 | 8:00 AM | 3,049 |
| 103 St-Corona Plaza (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 16,638 | 18,387 | 1,289 | 15,348 | 0 | 0 | 45,396 | 5:00 PM | 2,279 |
| 23 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 16,499 | 25,283 | 6,346 | 10,153 | 0 | 0 | 39,100 | 5:00 PM | 1,599 |
| 145 St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 16,448 | 22,773 | 6,684 | 9,764 | 6,790 | 6,056 | 44,540 | 5:00 PM | 1,967 |
| Nostrand Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 16,433 | 20,820 | 13,160 | 3,273 | 1,003 | 964 | 75,698 | 8:00 AM | 2,388 |
| Woodhaven Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 16,373 | 22,610 | 13,629 | 2,744 | 0 | 0 | 20,852 | 7:00 AM | 2,121 |
| Grand Av-Newtown (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 16,335 | 20,067 | 14,137 | 2,198 | 0 | 0 | 32,283 | 7:00 AM | 2,616 |
| Vernon Blvd-Jackson Av (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 16,227 | 17,460 | 3,794 | 12,432 | 8 | 8 | 85,239 | 5:00 PM | 2,375 |
| Grand Av-Newtown (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 16,204 | 19,913 | 2,128 | 14,076 | 0 | 0 | 36,134 | 6:00 PM | 2,036 |
| 168 St-Washington Hts (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 16,183 | 20,927 | 7,038 | 9,145 | 9,541 | 9,541 | 29,114 | 4:00 PM | 1,566 |
| 8 St-NYU (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 16,181 | 20,733 | 3,326 | 12,855 | 19 | 19 | 28,552 | 5:00 PM | 1,487 |
| 90 St-Elmhurst Av (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 16,179 | 17,435 | 2,721 | 13,459 | 6 | 6 | 69,125 | 5:00 PM | 1,842 |
| 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) | Downtown | 16,174 | 21,848 | 16,174 | 0 | 0 | 0 | 0 | 8:00 AM | 2,265 |
| Woodhaven Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 16,130 | 22,272 | 2,599 | 13,531 | 0 | 0 | 24,732 | 5:00 PM | 1,991 |
| Flatbush Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 16,030 | 22,181 | 16,030 | 0 | 0 | 0 | 0 | 8:00 AM | 2,241 |
| Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 15,925 | 23,666 | 7,784 | 8,141 | 3,497 | 2,834 | 11,322 | 8:00 AM | 2,019 |
| 3 Av-149 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 15,914 | 24,078 | 3,559 | 12,355 | 91 | 91 | 56,069 | 5:00 PM | 1,691 |
| 4 Av-9 St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 15,858 | 19,187 | 4,806 | 11,051 | 9,575 | 9,575 | 34,014 | 5:00 PM | 1,683 |
| WTC Cortlandt (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 15,836 | 15,876 | 14,232 | 1,603 | 0 | 0 | 17,934 | 5:00 PM | 2,444 |
| Brighton Beach (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 15,816 | 21,113 | 11,356 | 4,461 | 6,154 | 3,077 | 8,475 | 7:00 AM | 1,827 |
| 2 Av (![F](/src/mta_od_data/bullets/F.svg)) | Downtown | 15,807 | 20,051 | 4,324 | 11,483 | 0 | 0 | 66,114 | 6:00 PM | 1,625 |
| 145 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Uptown | 15,771 | 22,168 | 8,036 | 7,734 | 6,148 | 5,614 | 39,013 | 4:00 PM | 2,046 |
| 96 St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 15,740 | 19,571 | 12,180 | 3,560 | 27 | 27 | 44,254 | 8:00 AM | 1,855 |
| Utica Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 15,724 | 21,953 | 3,474 | 12,250 | 2,882 | 1,862 | 60,319 | 5:00 PM | 2,025 |
| 96 St (![Q](/src/mta_od_data/bullets/Q.svg)) | Last Stop | 15,702 | 21,215 | 0 | 15,702 | 0 | 0 | 0 | 5:00 PM | 1,589 |
| 116 St-Columbia (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 15,631 | 19,927 | 12,885 | 2,745 | 0 | 0 | 53,881 | 5:00 PM | 1,975 |
| Jamaica-179 St (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 15,543 | 23,319 | 15,543 | 0 | 6 | 6 | 0 | 7:00 AM | 2,606 |
| Canal St (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 15,485 | 20,634 | 13,803 | 1,682 | 6,886 | 6,886 | 8,191 | 5:00 PM | 1,592 |
| 96 St (![6](/src/mta_od_data/bullets/6.svg)) | The Bronx | 15,470 | 19,232 | 3,505 | 11,965 | 27 | 27 | 47,745 | 8:00 AM | 1,724 |
| 8 St-NYU (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 15,440 | 19,868 | 12,106 | 3,334 | 19 | 19 | 24,109 | 5:00 PM | 1,693 |
| 116 St-Columbia (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 15,379 | 19,607 | 2,508 | 12,871 | 0 | 0 | 55,035 | 9:00 AM | 1,616 |
| Prospect Park (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Southbound | 15,375 | 20,679 | 4,023 | 11,352 | 6,678 | 3,758 | 68,807 | 5:00 PM | 1,589 |
| Spring St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Downtown | 15,348 | 18,180 | 4,287 | 11,061 | 0 | 0 | 41,198 | 9:00 AM | 1,671 |
| 86 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 15,282 | 20,031 | 10,875 | 4,407 | 17 | 17 | 54,227 | 8:00 AM | 2,025 |
| 2 Av (![F](/src/mta_od_data/bullets/F.svg)) | Uptown | 15,233 | 19,358 | 10,746 | 4,487 | 0 | 0 | 63,776 | 8:00 AM | 1,507 |
| Prospect Park (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Northbound | 15,216 | 20,234 | 11,267 | 3,948 | 6,698 | 3,769 | 71,210 | 8:00 AM | 1,919 |
| Wall St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Uptown | 15,199 | 23,000 | 13,050 | 2,149 | 0 | 0 | 70,885 | 5:00 PM | 2,121 |
| Bergen St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 15,191 | 18,088 | 3,268 | 11,923 | 4,375 | 3,258 | 52,185 | 5:00 PM | 1,631 |
| Flatbush Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Last Stop | 15,160 | 20,986 | 0 | 15,160 | 0 | 0 | 0 | 6:00 PM | 1,721 |
| 86 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 15,091 | 19,751 | 4,273 | 10,817 | 17 | 17 | 60,810 | 5:00 PM | 1,522 |
| WTC Cortlandt (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 15,053 | 15,165 | 1,270 | 13,783 | 0 | 0 | 16,889 | 8:00 AM | 1,990 |
| Astor Pl (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 14,903 | 20,277 | 11,228 | 3,675 | 0 | 0 | 48,051 | 8:00 AM | 1,417 |
| Spring St (![C](/src/mta_od_data/bullets/C.svg) ![E](/src/mta_od_data/bullets/E.svg)) | Uptown | 14,903 | 17,655 | 10,344 | 4,560 | 0 | 0 | 40,306 | 5:00 PM | 1,877 |
| Wall St (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Downtown | 14,894 | 22,558 | 1,835 | 13,059 | 0 | 0 | 58,834 | 8:00 AM | 1,897 |
| Borough Hall (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Outbound | 14,770 | 22,336 | 6,002 | 8,768 | 1,578 | 1,578 | 41,050 | 5:00 PM | 1,580 |
| Jamaica-179 St (![F](/src/mta_od_data/bullets/F.svg)) | Last Stop | 14,698 | 22,062 | 0 | 14,698 | 6 | 6 | 0 | 5:00 PM | 2,255 |
| 57 St (![M](/src/mta_od_data/bullets/M.svg)) | Uptown | 14,629 | 17,655 | 5,439 | 9,191 | 329 | 329 | 60,779 | 8:00 AM | 1,472 |
| Canal St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Downtown | 14,483 | 19,505 | 3,858 | 10,625 | 8,882 | 8,882 | 15,974 | 8:00 AM | 1,551 |
| 57 St (![M](/src/mta_od_data/bullets/M.svg)) | Downtown | 14,257 | 17,182 | 8,518 | 5,739 | 329 | 329 | 61,660 | 5:00 PM | 1,571 |
| 46 St-Bliss St (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 14,144 | 16,184 | 9,437 | 4,706 | 749 | 749 | 87,354 | 8:00 AM | 1,873 |
| 5 Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 14,111 | 18,569 | 6,906 | 7,205 | 305 | 305 | 60,600 | 5:00 PM | 1,479 |
| 4 Av-9 St (![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 14,095 | 17,141 | 7,017 | 7,078 | 8,865 | 8,865 | 33,677 | 4:00 PM | 1,452 |
| 46 St-Bliss St (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 14,040 | 16,069 | 4,591 | 9,450 | 749 | 749 | 90,701 | 5:00 PM | 1,643 |
| Nevins St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg) ![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 13,892 | 18,888 | 7,756 | 6,136 | 5,266 | 2,775 | 97,595 | 8:00 AM | 2,518 |
| Houston St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 13,878 | 18,019 | 2,522 | 11,356 | 10 | 10 | 27,584 | 8:00 AM | 2,114 |
| 82 St-Jackson Hts (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 13,871 | 17,799 | 3,616 | 10,256 | 20 | 20 | 78,969 | 4:00 PM | 1,457 |
| South Ferry (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 13,816 | 20,217 | 13,816 | 0 | 2,361 | 2,361 | 0 | 5:00 PM | 1,788 |
| Astor Pl (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 13,684 | 18,503 | 2,815 | 10,870 | 0 | 0 | 42,887 | 6:00 PM | 1,334 |
| 111 St (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 13,636 | 14,014 | 10,907 | 2,728 | 0 | 0 | 50,527 | 7:00 AM | 1,983 |
| Whitehall St-South Ferry (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 13,617 | 20,378 | 6,535 | 7,082 | 1,485 | 1,464 | 12,026 | 5:00 PM | 1,777 |
| East Broadway (![F](/src/mta_od_data/bullets/F.svg)) | Brooklyn | 13,609 | 16,173 | 4,298 | 9,311 | 0 | 0 | 54,090 | 5:00 PM | 1,347 |
| York St (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 13,549 | 14,974 | 9,339 | 4,210 | 0 | 0 | 50,858 | 5:00 PM | 1,456 |
| E 180 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 13,451 | 18,329 | 4,586 | 8,865 | 6,786 | 3,767 | 32,324 | 6:00 PM | 1,905 |
| 5 Av/59 St (![N](/src/mta_od_data/bullets/N.svg) ![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Queens | 13,417 | 17,658 | 6,469 | 6,948 | 305 | 305 | 48,147 | 5:00 PM | 1,345 |
| Houston St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 13,407 | 17,273 | 10,740 | 2,668 | 10 | 10 | 26,266 | 5:00 PM | 2,044 |
| Astoria-Ditmars Blvd (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Manhattan | 13,256 | 20,230 | 13,256 | 0 | 0 | 0 | 0 | 8:00 AM | 2,132 |
| Parkchester (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 13,200 | 21,159 | 11,965 | 1,235 | 1,952 | 1,454 | 17,427 | 7:00 AM | 2,409 |
| East Broadway (![F](/src/mta_od_data/bullets/F.svg)) | Uptown | 13,180 | 15,656 | 8,846 | 4,334 | 0 | 0 | 55,863 | 8:00 AM | 1,242 |
| 82 St-Jackson Hts (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 13,149 | 16,924 | 9,849 | 3,300 | 20 | 20 | 98,183 | 8:00 AM | 1,268 |
| Church Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 13,006 | 21,280 | 10,852 | 2,155 | 1,020 | 599 | 60,355 | 8:00 AM | 1,943 |
| Astoria-Ditmars Blvd (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Last Stop | 12,949 | 19,770 | 0 | 12,949 | 0 | 0 | 0 | 6:00 PM | 1,745 |
| Mets-Willets Point (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 12,932 | 10,315 | 11,656 | 1,277 | 1,202 | 815 | 52,753 | 10:00 PM | 1,802 |
| Canarsie-Rockaway Pkwy (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 12,846 | 18,366 | 12,846 | 0 | 5 | 5 | 0 | 7:00 AM | 1,914 |
| Bergen St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Northbound | 12,840 | 15,152 | 10,793 | 2,047 | 2,142 | 2,142 | 56,416 | 8:00 AM | 1,688 |
| 111 St (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 12,727 | 13,076 | 2,354 | 10,374 | 0 | 0 | 36,312 | 5:00 PM | 1,422 |
| Parkchester (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 12,687 | 20,330 | 1,215 | 11,473 | 1,947 | 1,452 | 16,543 | 4:00 PM | 1,641 |
| 79 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 12,646 | 16,001 | 9,441 | 3,205 | 19 | 19 | 61,896 | 8:00 AM | 1,406 |
| Newkirk Plaza (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 12,607 | 16,920 | 3,291 | 9,315 | 4,070 | 2,240 | 45,473 | 6:00 PM | 1,529 |
| Church Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 12,595 | 20,817 | 2,043 | 10,552 | 502 | 341 | 58,438 | 6:00 PM | 1,600 |
| 79 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 12,544 | 15,854 | 3,149 | 9,395 | 19 | 19 | 68,478 | 5:00 PM | 1,286 |
| York St (![F](/src/mta_od_data/bullets/F.svg)) | Southbound | 12,490 | 13,727 | 3,414 | 9,076 | 0 | 0 | 49,312 | 5:00 PM | 1,293 |
| South Ferry (![1](/src/mta_od_data/bullets/1.svg)) | Last Stop | 12,453 | 18,615 | 0 | 12,453 | 1,253 | 1,253 | 0 | 8:00 AM | 1,341 |
| Canal St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 12,443 | 16,615 | 1,543 | 10,901 | 4,220 | 4,203 | 4,946 | 5:00 PM | 1,122 |
| Fulton St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Downtown | 12,246 | 17,085 | 1,267 | 10,979 | 6,553 | 6,553 | 4,495 | 8:00 AM | 1,482 |
| 63 Dr-Rego Park (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 12,211 | 17,483 | 9,580 | 2,631 | 0 | 0 | 14,016 | 8:00 AM | 1,738 |
| 30 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Manhattan | 12,050 | 19,571 | 11,648 | 402 | 0 | 0 | 21,916 | 8:00 AM | 2,109 |
| Marcy Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Outbound | 12,024 | 17,197 | 6,285 | 5,738 | 668 | 614 | 46,646 | 5:00 PM | 1,221 |
| Canal St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Brooklyn | 11,944 | 16,151 | 9,421 | 2,523 | 6,807 | 6,807 | 13,885 | 5:00 PM | 1,477 |
| Carroll St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Northbound | 11,908 | 14,009 | 10,101 | 1,807 | 535 | 535 | 48,362 | 8:00 AM | 1,884 |
| Myrtle-Wyckoff Avs (![M](/src/mta_od_data/bullets/M.svg)) | Inbound | 11,879 | 14,138 | 5,513 | 6,366 | 9,466 | 9,466 | 8,163 | 8:00 AM | 1,396 |
| Canarsie-Rockaway Pkwy (![L](/src/mta_od_data/bullets/L.svg)) | Last Stop | 11,773 | 16,840 | 0 | 11,773 | 5 | 5 | 0 | 5:00 PM | 1,374 |
| Cortlandt St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 11,756 | 17,658 | 5,631 | 6,126 | 2,043 | 2,043 | 14,154 | 8:00 AM | 1,377 |
| 125 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 11,714 | 16,225 | 3,777 | 7,937 | 153 | 153 | 39,819 | 5:00 PM | 1,157 |
| Carroll St (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 11,699 | 13,754 | 1,806 | 9,893 | 535 | 535 | 45,560 | 6:00 PM | 1,428 |
| 30 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Astoria | 11,689 | 18,987 | 437 | 11,252 | 0 | 0 | 21,380 | 5:00 PM | 1,520 |
| 116 St (![6](/src/mta_od_data/bullets/6.svg)) | The Bronx | 11,683 | 16,221 | 4,644 | 7,039 | 151 | 151 | 37,080 | 3:00 PM | 1,251 |
| DeKalb Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 11,681 | 12,697 | 9,472 | 2,209 | 0 | 0 | 51,257 | 8:00 AM | 1,784 |
| Newkirk Plaza (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 11,666 | 15,804 | 8,961 | 2,706 | 2,949 | 1,679 | 47,593 | 8:00 AM | 1,929 |
| 81 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 11,634 | 14,536 | 1,828 | 9,806 | 0 | 0 | 39,444 | 6:00 PM | 961 |
| 28 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 11,608 | 16,612 | 3,099 | 8,509 | 0 | 0 | 49,290 | 8:00 AM | 1,374 |
| Elmhurst Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 11,599 | 13,388 | 10,012 | 1,587 | 0 | 0 | 44,833 | 7:00 AM | 1,799 |
| 28 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 11,566 | 15,251 | 4,001 | 7,564 | 0 | 0 | 45,252 | 8:00 AM | 1,023 |
| Fulton St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Brooklyn | 11,557 | 16,142 | 10,358 | 1,199 | 6,634 | 6,634 | 4,177 | 5:00 PM | 1,358 |
| Prince St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 11,523 | 14,976 | 7,783 | 3,739 | 10 | 6 | 19,660 | 5:00 PM | 1,352 |
| 125 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 11,521 | 15,934 | 7,773 | 3,748 | 153 | 153 | 42,038 | 8:00 AM | 1,150 |
| 23 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 11,455 | 16,267 | 7,779 | 3,676 | 0 | 0 | 42,100 | 5:00 PM | 1,221 |
| Elmhurst Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 11,451 | 13,227 | 1,581 | 9,870 | 0 | 0 | 48,630 | 6:00 PM | 1,362 |
| Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 11,422 | 16,005 | 2,066 | 9,356 | 1,162 | 596 | 17,470 | 5:00 PM | 1,638 |
| Hunts Point Av (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 11,404 | 16,134 | 3,663 | 7,741 | 3,411 | 1,824 | 35,314 | 5:00 PM | 1,434 |
| 63 Dr-Rego Park (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 11,337 | 16,248 | 2,302 | 9,036 | 0 | 0 | 18,295 | 5:00 PM | 1,523 |
| 28 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 11,302 | 16,086 | 8,144 | 3,157 | 0 | 0 | 46,722 | 5:00 PM | 1,359 |
| 23 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 11,293 | 16,162 | 3,337 | 7,956 | 0 | 0 | 44,434 | 8:00 AM | 1,189 |
| 81 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 11,278 | 14,121 | 9,435 | 1,843 | 0 | 0 | 39,326 | 5:00 PM | 1,614 |
| 7 Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 11,274 | 13,823 | 1,301 | 9,973 | 338 | 181 | 29,845 | 5:00 PM | 1,403 |
| Marcy Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 11,269 | 16,135 | 5,409 | 5,861 | 590 | 574 | 43,159 | 8:00 AM | 1,317 |
| 7 Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Northbound | 11,227 | 13,787 | 9,831 | 1,396 | 314 | 169 | 32,110 | 8:00 AM | 1,779 |
| 116 St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 11,110 | 15,387 | 7,017 | 4,093 | 151 | 151 | 32,815 | 8:00 AM | 1,478 |
| 103 St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 11,097 | 14,796 | 7,447 | 3,649 | 53 | 53 | 40,366 | 8:00 AM | 1,506 |
| Myrtle-Wyckoff Avs (![M](/src/mta_od_data/bullets/M.svg)) | Middle Village | 11,068 | 12,997 | 5,793 | 5,275 | 8,456 | 8,456 | 8,075 | 5:00 PM | 1,256 |
| Steinway St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 11,037 | 16,927 | 3,681 | 7,356 | 16 | 16 | 39,733 | 5:00 PM | 1,311 |
| Spring St (![6](/src/mta_od_data/bullets/6.svg)) | Uptown | 11,029 | 12,960 | 9,158 | 1,871 | 0 | 0 | 20,123 | 5:00 PM | 1,151 |
| Prince St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 11,001 | 14,206 | 3,012 | 7,988 | 3 | 3 | 23,890 | 5:00 PM | 1,009 |
| DeKalb Av (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 10,944 | 11,923 | 1,906 | 9,039 | 0 | 0 | 48,103 | 6:00 PM | 1,324 |
| 110 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 10,864 | 13,205 | 2,003 | 8,861 | 0 | 0 | 65,904 | 5:00 PM | 990 |
| 110 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 10,854 | 13,190 | 8,926 | 1,928 | 0 | 0 | 64,838 | 8:00 AM | 1,094 |
| Sheepshead Bay (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 10,842 | 15,283 | 9,381 | 1,461 | 36 | 32 | 18,369 | 8:00 AM | 1,663 |
| 28 St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 10,797 | 14,252 | 6,865 | 3,933 | 0 | 0 | 41,807 | 5:00 PM | 1,267 |
| Cortlandt St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 10,790 | 16,116 | 5,227 | 5,563 | 1,732 | 1,732 | 14,892 | 5:00 PM | 1,283 |
| Broadway (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Manhattan | 10,751 | 11,299 | 10,259 | 493 | 0 | 0 | 33,072 | 8:00 AM | 1,905 |
| Spring St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 10,695 | 12,500 | 1,332 | 9,362 | 0 | 0 | 14,515 | 5:00 PM | 894 |
| 137 St-City College (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 10,686 | 14,838 | 8,601 | 2,085 | 0 | 0 | 42,841 | 8:00 AM | 1,250 |
| 21 St-Queensbridge (![M](/src/mta_od_data/bullets/M.svg)) | Manhattan | 10,684 | 13,132 | 7,179 | 3,505 | 22 | 22 | 73,751 | 8:00 AM | 1,368 |
| Christopher St-Stonewall (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 10,629 | 11,519 | 1,978 | 8,651 | 0 | 0 | 36,961 | 6:00 PM | 1,000 |
| Church Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Flatbush | 10,621 | 14,097 | 1,889 | 8,732 | 2,899 | 1,449 | 21,996 | 5:00 PM | 2,130 |
| Church Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Northbound | 10,612 | 13,697 | 8,412 | 2,200 | 2,682 | 1,359 | 15,938 | 7:00 AM | 1,589 |
| 137 St-City College (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 10,610 | 14,723 | 2,074 | 8,537 | 0 | 0 | 43,698 | 6:00 PM | 931 |
| Broadway (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Astoria | 10,579 | 11,140 | 514 | 10,065 | 0 | 0 | 32,118 | 5:00 PM | 1,394 |
| 103 St (![6](/src/mta_od_data/bullets/6.svg)) | The Bronx | 10,480 | 13,974 | 3,547 | 6,933 | 53 | 53 | 44,318 | 4:00 PM | 995 |
| 86 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 10,439 | 12,226 | 2,299 | 8,140 | 0 | 0 | 33,132 | 6:00 PM | 1,051 |
| Steinway St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 10,434 | 16,008 | 6,985 | 3,449 | 16 | 16 | 34,829 | 8:00 AM | 1,555 |
| 103 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 10,407 | 13,144 | 8,668 | 1,739 | 0 | 0 | 72,025 | 8:00 AM | 1,348 |
| 103 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 10,347 | 13,054 | 1,764 | 8,583 | 0 | 0 | 73,002 | 5:00 PM | 1,034 |
| Canal St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 10,303 | 14,400 | 5,008 | 5,296 | 5,245 | 5,223 | 15,700 | 5:00 PM | 1,097 |
| Christopher St-Stonewall (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 10,267 | 11,052 | 8,225 | 2,041 | 0 | 0 | 34,965 | 5:00 PM | 940 |
| High St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 10,249 | 13,070 | 7,342 | 2,907 | 2 | 2 | 89,364 | 8:00 AM | 1,203 |
| 135 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 10,242 | 16,088 | 7,143 | 3,099 | 833 | 592 | 38,644 | 8:00 AM | 1,376 |
| 21 St-Queensbridge (![M](/src/mta_od_data/bullets/M.svg)) | Outbound | 10,228 | 12,637 | 3,411 | 6,817 | 22 | 22 | 75,913 | 5:00 PM | 1,065 |
| 86 St (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 10,212 | 12,417 | 10,207 | 5 | 0 | 0 | 4,747 | 8:00 AM | 1,337 |
| 8 Av (![N](/src/mta_od_data/bullets/N.svg)) | Manhattan | 10,198 | 12,610 | 6,854 | 3,345 | 0 | 0 | 25,846 | 8:00 AM | 1,183 |
| Euclid Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 10,145 | 14,451 | 8,892 | 1,254 | 2,031 | 1,267 | 35,297 | 7:00 AM | 1,532 |
| Greenpoint Av (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 10,095 | 11,293 | 4,932 | 5,163 | 0 | 0 | 27,115 | 5:00 PM | 1,138 |
| 86 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 10,045 | 11,786 | 7,905 | 2,140 | 0 | 0 | 33,264 | 8:00 AM | 1,227 |
| Greenpoint Av (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 9,991 | 11,136 | 4,976 | 5,015 | 0 | 0 | 26,945 | 6:00 PM | 955 |
| 8 Av (![N](/src/mta_od_data/bullets/N.svg)) | Coney Island | 9,977 | 12,404 | 3,408 | 6,569 | 0 | 0 | 25,308 | 5:00 PM | 1,056 |
| High St (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 9,933 | 12,713 | 2,623 | 7,310 | 2 | 2 | 88,049 | 5:00 PM | 1,185 |
| World Trade Center (![E](/src/mta_od_data/bullets/E.svg)) | Uptown | 9,806 | 14,295 | 9,806 | 0 | 2,840 | 2,840 | 0 | 5:00 PM | 1,553 |
| 135 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 9,753 | 15,366 | 2,849 | 6,904 | 350 | 350 | 36,692 | 5:00 PM | 962 |
| 72 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 9,734 | 10,131 | 1,487 | 8,247 | 0 | 0 | 47,764 | 5:00 PM | 923 |
| 33 St-Rawson St (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 9,677 | 12,400 | 4,476 | 5,201 | 10 | 10 | 94,719 | 7:00 AM | 1,324 |
| 40 St-Lowery St (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 9,662 | 11,832 | 3,203 | 6,459 | 223 | 223 | 96,947 | 5:00 PM | 1,147 |
| Borough Hall (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 9,660 | 14,353 | 6,774 | 2,886 | 2,550 | 2,550 | 40,120 | 8:00 AM | 1,431 |
| 40 St-Lowery St (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 9,648 | 11,806 | 6,388 | 3,260 | 223 | 223 | 93,532 | 8:00 AM | 1,596 |
| 33 St-Rawson St (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 9,629 | 12,350 | 4,998 | 4,631 | 10 | 10 | 98,408 | 3:00 PM | 1,159 |
| 86 St (![R](/src/mta_od_data/bullets/R.svg)) | Bay Ridge | 9,562 | 11,632 | 4 | 9,558 | 0 | 0 | 4,445 | 5:00 PM | 1,309 |
| Nassau Av (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 9,512 | 11,313 | 4,479 | 5,033 | 0 | 0 | 27,482 | 8:00 AM | 990 |
| Brighton Beach (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 9,461 | 13,182 | 1,578 | 7,883 | 263 | 132 | 11,652 | 5:00 PM | 952 |
| Euclid Av (![A](/src/mta_od_data/bullets/A.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Queens | 9,461 | 13,508 | 1,098 | 8,363 | 1,753 | 1,128 | 32,595 | 4:00 PM | 970 |
| 72 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 9,402 | 9,808 | 7,957 | 1,445 | 0 | 0 | 47,316 | 4:00 PM | 971 |
| Nassau Av (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 9,402 | 11,274 | 4,787 | 4,615 | 0 | 0 | 27,432 | 5:00 PM | 1,056 |
| Astoria Blvd (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Manhattan | 9,382 | 2,655 | 9,222 | 160 | 0 | 0 | 13,096 | 8:00 AM | 1,714 |
| World Trade Center (![E](/src/mta_od_data/bullets/E.svg)) | Last Stop | 9,331 | 13,649 | 0 | 9,331 | 1,956 | 1,956 | 0 | 8:00 AM | 1,324 |
| Borough Hall (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Outbound | 9,263 | 13,827 | 3,828 | 5,435 | 1,705 | 1,705 | 36,587 | 5:00 PM | 1,082 |
| Astoria Blvd (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Astoria | 9,197 | 2,604 | 164 | 9,033 | 0 | 0 | 12,785 | 5:00 PM | 1,247 |
| 96 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 9,158 | 11,822 | 2,418 | 6,740 | 0 | 0 | 28,691 | 5:00 PM | 942 |
| 110 St (![6](/src/mta_od_data/bullets/6.svg)) | Downtown | 9,065 | 11,747 | 6,624 | 2,441 | 3 | 3 | 37,391 | 8:00 AM | 1,254 |
| Hunts Point Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 9,034 | 12,668 | 6,821 | 2,214 | 1,063 | 650 | 38,651 | 7:00 AM | 1,268 |
| 175 St (![A](/src/mta_od_data/bullets/A.svg)) | Downtown | 8,987 | 14,968 | 8,601 | 387 | 0 | 0 | 23,447 | 7:00 AM | 1,054 |
| Jefferson St (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 8,894 | 8,405 | 1,585 | 7,310 | 0 | 0 | 55,557 | 6:00 PM | 984 |
| Jefferson St (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 8,812 | 8,302 | 7,134 | 1,678 | 0 | 0 | 59,051 | 8:00 AM | 939 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 8,801 | 11,713 | 1,931 | 6,870 | 0 | 0 | 73,728 | 6:00 PM | 1,192 |
| Graham Av (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 8,786 | 10,485 | 1,217 | 7,569 | 0 | 0 | 74,609 | 6:00 PM | 1,119 |
| Church Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 8,749 | 11,546 | 8,023 | 725 | 651 | 326 | 24,738 | 7:00 AM | 1,604 |
| Graham Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 8,728 | 10,413 | 7,547 | 1,181 | 0 | 0 | 77,397 | 8:00 AM | 1,416 |
| 96 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 8,718 | 11,260 | 6,468 | 2,249 | 0 | 0 | 28,936 | 8:00 AM | 1,052 |
| 7 Av (![B](/src/mta_od_data/bullets/B.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 8,619 | 11,445 | 6,766 | 1,853 | 0 | 0 | 76,849 | 8:00 AM | 1,479 |
| 175 St (![A](/src/mta_od_data/bullets/A.svg)) | Uptown | 8,611 | 14,326 | 333 | 8,278 | 0 | 0 | 23,234 | 5:00 PM | 1,088 |
| 53 St (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 8,583 | 10,566 | 6,530 | 2,053 | 180 | 180 | 24,557 | 7:00 AM | 1,027 |
| 125 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 8,552 | 9,478 | 6,868 | 1,684 | 0 | 0 | 49,758 | 5:00 PM | 992 |
| 125 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 8,547 | 9,458 | 1,619 | 6,928 | 0 | 0 | 50,615 | 5:00 PM | 755 |
| 110 St (![6](/src/mta_od_data/bullets/6.svg)) | The Bronx | 8,538 | 11,071 | 2,396 | 6,142 | 3 | 3 | 41,723 | 5:00 PM | 890 |
| Roosevelt Island (![M](/src/mta_od_data/bullets/M.svg)) | Downtown | 8,460 | 9,128 | 7,220 | 1,240 | 238 | 238 | 79,690 | 8:00 AM | 1,154 |
| 181 St (![A](/src/mta_od_data/bullets/A.svg)) | Downtown | 8,419 | 11,975 | 8,040 | 380 | 0 | 0 | 15,793 | 8:00 AM | 1,303 |
| 181 St (![A](/src/mta_od_data/bullets/A.svg)) | Uptown | 8,339 | 11,847 | 324 | 8,015 | 0 | 0 | 15,552 | 6:00 PM | 1,116 |
| Canal St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 8,338 | 11,391 | 3,459 | 4,879 | 2,767 | 2,754 | 18,254 | 5:00 PM | 859 |
| Roosevelt Island (![M](/src/mta_od_data/bullets/M.svg)) | Queens | 8,244 | 8,928 | 1,164 | 7,080 | 238 | 238 | 81,566 | 5:00 PM | 971 |
| 157 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 8,169 | 12,800 | 5,973 | 2,196 | 0 | 0 | 35,085 | 8:00 AM | 954 |
| 157 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 8,135 | 12,736 | 2,220 | 5,915 | 0 | 0 | 36,040 | 5:00 PM | 813 |
| 116 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 8,119 | 11,955 | 2,264 | 5,856 | 65 | 65 | 45,493 | 5:00 PM | 835 |
| 116 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 8,084 | 11,876 | 5,901 | 2,183 | 65 | 65 | 47,629 | 8:00 AM | 993 |
| Bedford-Nostrand Avs (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 8,042 | 10,188 | 4,479 | 3,563 | 0 | 0 | 26,178 | 8:00 AM | 852 |
| 181 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 7,993 | 11,455 | 6,403 | 1,591 | 0 | 0 | 31,804 | 7:00 AM | 925 |
| Fordham Rd (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 7,930 | 11,307 | 7,394 | 536 | 0 | 0 | 21,407 | 7:00 AM | 957 |
| 181 St (![1](/src/mta_od_data/bullets/1.svg)) | The Bronx | 7,872 | 11,300 | 1,837 | 6,035 | 0 | 0 | 30,117 | 5:00 PM | 818 |
| Flushing Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Manhattan | 7,805 | 9,940 | 3,752 | 4,053 | 373 | 186 | 26,711 | 5:00 PM | 1,158 |
| Flushing Av (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Outbound | 7,786 | 9,918 | 4,150 | 3,636 | 223 | 112 | 30,087 | 8:00 AM | 1,189 |
| Livonia Av (![L](/src/mta_od_data/bullets/L.svg)) | Canarsie | 7,686 | 10,224 | 1,746 | 5,939 | 5,162 | 5,162 | 15,175 | 5:00 PM | 732 |
| Halsey St (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 7,667 | 8,348 | 6,040 | 1,627 | 0 | 0 | 31,472 | 8:00 AM | 1,009 |
| Church Av (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 7,609 | 10,020 | 836 | 6,773 | 43 | 39 | 15,164 | 5:00 PM | 893 |
| Fordham Rd (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 7,589 | 10,852 | 620 | 6,969 | 0 | 0 | 20,518 | 5:00 PM | 827 |
| 45 St (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 7,587 | 9,093 | 6,369 | 1,219 | 53 | 53 | 29,868 | 7:00 AM | 1,030 |
| 167 St (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 7,487 | 9,761 | 6,393 | 1,094 | 0 | 0 | 47,306 | 7:00 AM | 1,017 |
| 231 St (![1](/src/mta_od_data/bullets/1.svg)) | Manhattan | 7,431 | 10,821 | 7,308 | 123 | 0 | 0 | 8,918 | 7:00 AM | 1,123 |
| Franklin Av (![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 7,412 | 10,308 | 3,550 | 3,861 | 3,648 | 3,648 | 24,661 | 8:00 AM | 870 |
| Burnside Av (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 7,357 | 11,124 | 6,566 | 791 | 34 | 34 | 31,694 | 7:00 AM | 870 |
| 3 Av-138 St (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 7,325 | 9,893 | 5,831 | 1,494 | 234 | 137 | 53,284 | 8:00 AM | 1,135 |
| Fordham Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 7,325 | 13,428 | 7,149 | 175 | 261 | 261 | 14,557 | 7:00 AM | 902 |
| Halsey St (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 7,322 | 7,973 | 1,553 | 5,768 | 0 | 0 | 29,227 | 5:00 PM | 877 |
| Chambers St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Downtown | 7,307 | 10,285 | 1,475 | 5,832 | 4,011 | 4,011 | 13,999 | 8:00 AM | 1,021 |
| Court St (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 7,303 | 10,630 | 2,222 | 5,081 | 2,525 | 2,525 | 17,241 | 8:00 AM | 917 |
| Inwood-207 St (![A](/src/mta_od_data/bullets/A.svg)) | Downtown | 7,299 | 10,754 | 7,299 | 0 | 0 | 0 | 0 | 8:00 AM | 1,040 |
| Briarwood (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 7,286 | 9,249 | 5,421 | 1,865 | 2,774 | 1,547 | 37,658 | 5:00 AM | 886 |
| 231 St (![1](/src/mta_od_data/bullets/1.svg)) | Van Cortlandt | 7,285 | 10,611 | 117 | 7,169 | 0 | 0 | 8,626 | 5:00 PM | 846 |
| 167 St (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 7,274 | 9,506 | 1,164 | 6,110 | 94 | 47 | 44,199 | 4:00 PM | 817 |
| Kingsbridge Rd (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 7,263 | 10,100 | 6,849 | 413 | 0 | 0 | 15,094 | 7:00 AM | 1,056 |
| Burnside Av (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 7,229 | 10,901 | 1,054 | 6,175 | 496 | 265 | 29,868 | 4:00 PM | 711 |
| Union St (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 7,216 | 8,250 | 5,593 | 1,623 | 2 | 2 | 42,028 | 8:00 AM | 1,082 |
| Clinton-Washington Avs (![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 7,212 | 8,449 | 5,625 | 1,588 | 0 | 0 | 26,624 | 8:00 AM | 1,331 |
| Bedford-Nostrand Avs (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 7,198 | 9,143 | 3,261 | 3,937 | 0 | 0 | 24,850 | 5:00 PM | 690 |
| Tremont Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 7,196 | 11,710 | 6,540 | 656 | 842 | 619 | 24,000 | 8:00 AM | 1,222 |
| Fulton St (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 7,173 | 7,486 | 3,548 | 3,625 | 0 | 0 | 27,049 | 6:00 PM | 626 |
| 53 St (![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 7,156 | 8,800 | 1,476 | 5,680 | 180 | 180 | 25,312 | 5:00 PM | 741 |
| 3 Av (![L](/src/mta_od_data/bullets/L.svg)) | Brooklyn | 7,155 | 7,455 | 3,749 | 3,406 | 0 | 0 | 112,146 | 5:00 PM | 774 |
| 145 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 7,139 | 9,753 | 1,661 | 5,478 | 0 | 0 | 40,293 | 5:00 PM | 689 |
| Fordham Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Northbound | 7,088 | 13,013 | 199 | 6,889 | 273 | 267 | 14,174 | 5:00 PM | 843 |
| 145 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 7,086 | 9,699 | 5,478 | 1,609 | 0 | 0 | 39,448 | 8:00 AM | 765 |
| Livonia Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 7,083 | 9,442 | 5,530 | 1,552 | 3,994 | 3,994 | 16,511 | 8:00 AM | 767 |
| Franklin Av (![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 7,072 | 9,758 | 3,529 | 3,543 | 3,613 | 3,613 | 22,577 | 6:00 PM | 671 |
| Inwood-207 St (![A](/src/mta_od_data/bullets/A.svg)) | Last Stop | 7,052 | 10,392 | 0 | 7,052 | 0 | 0 | 0 | 6:00 PM | 767 |
| Morgan Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 6,985 | 7,764 | 5,859 | 1,126 | 0 | 0 | 65,059 | 8:00 AM | 816 |
| Morgan Av (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 6,979 | 7,760 | 998 | 5,981 | 0 | 0 | 61,869 | 6:00 PM | 787 |
| 46 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 6,968 | 9,561 | 5,204 | 1,764 | 9 | 9 | 33,074 | 8:00 AM | 1,130 |
| 110 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 6,966 | 8,548 | 5,292 | 1,674 | 0 | 0 | 23,577 | 8:00 AM | 882 |
| 45 St (![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 6,957 | 8,347 | 1,096 | 5,860 | 53 | 53 | 29,895 | 5:00 PM | 769 |
| 67 Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 6,952 | 9,787 | 4,727 | 2,225 | 0 | 0 | 11,920 | 7:00 AM | 918 |
| Winthrop St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 6,942 | 7,382 | 6,596 | 347 | 0 | 0 | 32,414 | 8:00 AM | 861 |
| 3 Av-138 St (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 6,933 | 9,365 | 1,449 | 5,483 | 40 | 40 | 50,087 | 5:00 PM | 728 |
| 67 Av (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 6,924 | 9,773 | 2,377 | 4,546 | 0 | 0 | 16,050 | 5:00 PM | 731 |
| 46 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 6,902 | 9,481 | 1,738 | 5,164 | 9 | 9 | 38,251 | 6:00 PM | 827 |
| Tremont Av (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Northbound | 6,871 | 11,273 | 689 | 6,182 | 903 | 649 | 23,066 | 5:00 PM | 1,225 |
| Kingsbridge Rd (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 6,870 | 9,566 | 439 | 6,431 | 0 | 0 | 14,706 | 4:00 PM | 692 |
| Union St (![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 6,863 | 7,857 | 1,530 | 5,333 | 2 | 2 | 39,225 | 6:00 PM | 885 |
| Rector St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 6,859 | 9,963 | 6,290 | 569 | 0 | 0 | 13,247 | 5:00 PM | 789 |
| Bay Ridge Av (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 6,822 | 8,501 | 6,355 | 467 | 0 | 0 | 19,166 | 8:00 AM | 984 |
| Winthrop St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Flatbush | 6,806 | 7,240 | 381 | 6,425 | 0 | 0 | 30,348 | 6:00 PM | 671 |
| Court St (![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 6,786 | 9,980 | 4,114 | 2,671 | 2,525 | 2,525 | 15,890 | 5:00 PM | 860 |
| Grand Army Plaza (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Outbound | 6,743 | 8,831 | 1,488 | 5,254 | 63 | 63 | 35,632 | 6:00 PM | 948 |
| Hoyt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Outbound | 6,740 | 8,685 | 3,651 | 3,090 | 0 | 0 | 37,325 | 5:00 PM | 787 |
| Clinton-Washington Avs (![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 6,733 | 7,888 | 1,397 | 5,336 | 0 | 0 | 24,723 | 6:00 PM | 859 |
| 18 St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 6,691 | 9,863 | 4,365 | 2,326 | 0 | 0 | 41,410 | 5:00 PM | 762 |
| Northern Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 6,621 | 8,107 | 4,455 | 2,166 | 4 | 4 | 30,382 | 8:00 AM | 942 |
| 110 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 6,605 | 8,101 | 1,540 | 5,065 | 0 | 0 | 23,727 | 5:00 PM | 696 |
| 169 St (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 6,601 | 8,792 | 6,509 | 92 | 0 | 0 | 14,359 | 7:00 AM | 804 |
| Rockaway Blvd (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 6,599 | 9,137 | 5,626 | 973 | 693 | 395 | 22,427 | 7:00 AM | 919 |
| 18 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 6,559 | 9,772 | 2,104 | 4,454 | 0 | 0 | 43,317 | 8:00 AM | 795 |
| Grand Army Plaza (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 6,527 | 8,569 | 5,054 | 1,473 | 63 | 63 | 33,795 | 8:00 AM | 1,131 |
| Bay Ridge Av (![R](/src/mta_od_data/bullets/R.svg)) | Bay Ridge | 6,494 | 8,097 | 445 | 6,050 | 0 | 0 | 17,971 | 6:00 PM | 749 |
| Junius St (![3](/src/mta_od_data/bullets/3.svg)) | New Lots | 6,484 | 8,570 | 1,766 | 4,718 | 4,898 | 4,898 | 6,811 | 4:00 PM | 636 |
| Junius St (![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 6,477 | 8,423 | 4,727 | 1,750 | 4,257 | 4,257 | 8,002 | 7:00 AM | 693 |
| 191 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 6,455 | 8,603 | 5,224 | 1,231 | 0 | 0 | 28,171 | 7:00 AM | 884 |
| 52 St (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 6,451 | 9,437 | 3,279 | 3,172 | 0 | 0 | 92,119 | 8:00 AM | 637 |
| Kingston-Throop Avs (![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 6,446 | 8,165 | 4,997 | 1,449 | 0 | 0 | 19,389 | 8:00 AM | 936 |
| Rector St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 6,348 | 9,250 | 321 | 6,026 | 0 | 0 | 12,132 | 8:00 AM | 678 |
| 169 St (![F](/src/mta_od_data/bullets/F.svg)) | Jamaica | 6,289 | 8,381 | 101 | 6,188 | 0 | 0 | 14,019 | 5:00 PM | 752 |
| Gates Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 6,278 | 8,347 | 4,541 | 1,737 | 28 | 28 | 17,411 | 8:00 AM | 893 |
| 167 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 6,269 | 9,583 | 5,557 | 713 | 0 | 0 | 27,143 | 7:00 AM | 760 |
| Bay Pkwy (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 6,269 | 8,610 | 5,551 | 717 | 8 | 8 | 7,022 | 7:00 AM | 910 |
| Parsons Blvd (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 6,244 | 7,700 | 5,839 | 404 | 289 | 146 | 21,556 | 7:00 AM | 1,027 |
| Newkirk Av-Little Haiti (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 6,233 | 8,159 | 6,040 | 193 | 0 | 0 | 15,837 | 7:00 AM | 984 |
| Hoyt St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 6,225 | 8,073 | 2,710 | 3,515 | 0 | 0 | 40,296 | 8:00 AM | 704 |
| 110 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 6,208 | 9,538 | 4,664 | 1,544 | 21 | 21 | 51,986 | 8:00 AM | 833 |
| Montrose Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 6,197 | 7,338 | 5,093 | 1,104 | 0 | 0 | 69,814 | 8:00 AM | 936 |
| Simpson St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 6,185 | 8,874 | 1,405 | 4,780 | 0 | 0 | 36,621 | 5:00 PM | 631 |
| Grand St (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 6,181 | 7,323 | 1,164 | 5,018 | 0 | 0 | 70,809 | 5:00 PM | 638 |
| Montrose Av (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 6,175 | 7,299 | 1,027 | 5,149 | 0 | 0 | 66,824 | 6:00 PM | 727 |
| 170 St (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 6,154 | 9,007 | 5,094 | 1,059 | 0 | 0 | 43,305 | 7:00 AM | 863 |
| Chambers St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Brooklyn | 6,141 | 8,660 | 4,007 | 2,135 | 2,886 | 2,886 | 12,401 | 5:00 PM | 687 |
| Bay Pkwy (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 6,135 | 8,430 | 699 | 5,436 | 8 | 8 | 7,022 | 6:00 PM | 754 |
| Simpson St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 6,114 | 8,746 | 4,837 | 1,278 | 0 | 0 | 39,169 | 7:00 AM | 743 |
| Parsons Blvd (![F](/src/mta_od_data/bullets/F.svg)) | Jamaica | 6,104 | 7,603 | 541 | 5,564 | 491 | 247 | 20,244 | 5:00 PM | 709 |
| Rockaway Blvd (![A](/src/mta_od_data/bullets/A.svg)) | Outbound | 6,095 | 8,421 | 705 | 5,390 | 98 | 98 | 20,083 | 5:00 PM | 772 |
| 167 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Northbound | 6,070 | 9,279 | 654 | 5,417 | 0 | 0 | 27,410 | 4:00 PM | 594 |
| 110 St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Uptown | 6,057 | 9,304 | 1,396 | 4,661 | 21 | 21 | 49,952 | 5:00 PM | 608 |
| 36 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Manhattan | 6,052 | 7,578 | 5,481 | 572 | 0 | 0 | 42,759 | 8:00 AM | 807 |
| Northern Blvd (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 6,051 | 7,432 | 1,927 | 4,125 | 4 | 4 | 35,864 | 5:00 PM | 723 |
| Avenue U (![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 5,966 | 8,107 | 5,011 | 955 | 0 | 0 | 14,093 | 7:00 AM | 848 |
| Grand St (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 5,966 | 7,076 | 4,818 | 1,147 | 0 | 0 | 73,760 | 8:00 AM | 711 |
| Bay Pkwy (![N](/src/mta_od_data/bullets/N.svg)) | Manhattan | 5,953 | 7,300 | 5,210 | 743 | 0 | 0 | 12,402 | 7:00 AM | 861 |
| 170 St (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 5,932 | 8,688 | 1,050 | 4,882 | 0 | 0 | 40,073 | 4:00 PM | 657 |
| 36 Av (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Astoria | 5,926 | 7,450 | 513 | 5,413 | 0 | 0 | 41,670 | 6:00 PM | 639 |
| Gates Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Outbound | 5,920 | 7,896 | 1,704 | 4,216 | 28 | 28 | 17,193 | 6:00 PM | 730 |
| Clark St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Outbound | 5,909 | 6,456 | 1,875 | 4,034 | 0 | 0 | 40,147 | 5:00 PM | 686 |
| Fort Hamilton Pkwy (![N](/src/mta_od_data/bullets/N.svg)) | Manhattan | 5,858 | 4,916 | 4,621 | 1,237 | 0 | 0 | 24,570 | 7:00 AM | 892 |
| Halsey St (![J](/src/mta_od_data/bullets/J.svg)) | Manhattan | 5,853 | 7,970 | 3,867 | 1,987 | 40 | 40 | 15,694 | 8:00 AM | 804 |
| 3 Av (![L](/src/mta_od_data/bullets/L.svg)) | West Side | 5,830 | 6,027 | 2,471 | 3,359 | 0 | 0 | 114,496 | 8:00 AM | 561 |
| Mosholu Pkwy (![4](/src/mta_od_data/bullets/4.svg)) | Woodlawn | 5,822 | 9,284 | 65 | 5,757 | 0 | 0 | 5,244 | 4:00 PM | 559 |
| Mosholu Pkwy (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 5,792 | 9,232 | 5,727 | 65 | 0 | 0 | 5,476 | 7:00 AM | 725 |
| Clinton-Washington Avs (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 5,787 | 6,429 | 2,523 | 3,264 | 0 | 0 | 27,333 | 5:00 PM | 604 |
| Broad St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Last Stop | 5,762 | 9,183 | 0 | 5,762 | 0 | 0 | 0 | 8:00 AM | 1,030 |
| Newkirk Av-Little Haiti (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Flatbush | 5,738 | 7,511 | 166 | 5,572 | 0 | 0 | 14,994 | 6:00 PM | 703 |
| Pelham Pkwy (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 5,698 | 9,260 | 1,098 | 4,600 | 0 | 0 | 18,110 | 5:00 PM | 675 |
| Bay Pkwy (![N](/src/mta_od_data/bullets/N.svg)) | Coney Island | 5,688 | 6,978 | 704 | 4,984 | 0 | 0 | 12,361 | 6:00 PM | 702 |
| Dyckman St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 5,682 | 7,099 | 4,926 | 755 | 0 | 0 | 24,476 | 7:00 AM | 699 |
| Fort Hamilton Pkwy (![N](/src/mta_od_data/bullets/N.svg)) | Coney Island | 5,670 | 4,771 | 1,253 | 4,417 | 0 | 0 | 24,299 | 6:00 PM | 652 |
| 191 St (![1](/src/mta_od_data/bullets/1.svg)) | The Bronx | 5,669 | 7,591 | 988 | 4,681 | 0 | 0 | 27,274 | 5:00 PM | 586 |
| 116 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 5,585 | 8,055 | 3,663 | 1,923 | 10 | 10 | 21,589 | 8:00 AM | 654 |
| Avenue U (![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 5,565 | 7,575 | 931 | 4,634 | 0 | 0 | 18,596 | 5:00 PM | 670 |
| Dyckman St (![A](/src/mta_od_data/bullets/A.svg)) | Downtown | 5,564 | 7,803 | 5,562 | 2 | 4 | 2 | 7,297 | 8:00 AM | 745 |
| Kingston-Throop Avs (![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 5,553 | 7,046 | 1,084 | 4,469 | 0 | 0 | 17,234 | 5:00 PM | 638 |
| Franklin St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 5,547 | 6,094 | 1,316 | 4,231 | 2 | 2 | 22,928 | 8:00 AM | 747 |
| Pelham Pkwy (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 5,544 | 8,947 | 4,574 | 969 | 0 | 0 | 19,663 | 7:00 AM | 730 |
| Woodlawn (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 5,541 | 7,741 | 5,541 | 0 | 0 | 0 | 0 | 7:00 AM | 764 |
| 135 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 5,529 | 7,430 | 3,883 | 1,646 | 482 | 417 | 24,239 | 8:00 AM | 612 |
| Franklin St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 5,504 | 5,993 | 4,071 | 1,432 | 2 | 2 | 22,225 | 5:00 PM | 688 |
| 174 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 5,502 | 7,959 | 4,366 | 1,136 | 243 | 125 | 33,641 | 7:00 AM | 686 |
| 79 St (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 5,502 | 6,911 | 4,765 | 736 | 0 | 0 | 19,408 | 7:00 AM | 958 |
| Bedford Park Blvd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 5,495 | 8,499 | 5,225 | 270 | 415 | 207 | 4,718 | 7:00 AM | 893 |
| Ozone Park-Lefferts Blvd (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 5,473 | 8,398 | 5,473 | 0 | 0 | 0 | 0 | 7:00 AM | 999 |
| Dyckman St (![A](/src/mta_od_data/bullets/A.svg)) | Uptown | 5,466 | 7,670 | 12 | 5,453 | 0 | 0 | 7,040 | 5:00 PM | 620 |
| Cortelyou Rd (![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 5,447 | 7,080 | 4,486 | 961 | 0 | 0 | 23,883 | 8:00 AM | 794 |
| 116 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 5,407 | 7,786 | 1,911 | 3,496 | 10 | 10 | 21,772 | 5:00 PM | 564 |
| Prospect Av (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 5,379 | 6,700 | 4,325 | 1,054 | 22 | 22 | 40,786 | 8:00 AM | 838 |
| Broad St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Brooklyn | 5,376 | 8,565 | 5,376 | 0 | 0 | 0 | 0 | 5:00 PM | 1,029 |
| Elder Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 5,374 | 7,443 | 4,811 | 563 | 0 | 0 | 20,146 | 7:00 AM | 789 |
| Clark St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 5,373 | 5,861 | 3,669 | 1,704 | 0 | 0 | 45,190 | 8:00 AM | 750 |
| Fort Hamilton Pkwy (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Northbound | 5,365 | 6,795 | 5,067 | 298 | 0 | 0 | 22,873 | 8:00 AM | 955 |
| 79 St (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 5,343 | 6,712 | 732 | 4,611 | 0 | 0 | 19,097 | 5:00 PM | 700 |
| Morrison Av-Soundview (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 5,338 | 7,592 | 4,573 | 765 | 0 | 0 | 16,136 | 7:00 AM | 907 |
| 135 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 5,324 | 7,145 | 1,652 | 3,672 | 352 | 352 | 19,805 | 5:00 PM | 479 |
| Woodlawn (![4](/src/mta_od_data/bullets/4.svg)) | Last Stop | 5,309 | 7,418 | 0 | 5,309 | 0 | 0 | 0 | 5:00 PM | 642 |
| 15 St-Prospect Park (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Northbound | 5,306 | 7,104 | 4,848 | 459 | 3 | 3 | 27,481 | 8:00 AM | 892 |
| Sutter Av-Rutland Rd (![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 5,305 | 7,488 | 4,608 | 697 | 18 | 18 | 17,207 | 7:00 AM | 767 |
| 69 St (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 5,302 | 6,902 | 2,670 | 2,632 | 0 | 0 | 86,634 | 5:00 PM | 461 |
| Parkside Av (![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 5,292 | 6,066 | 4,622 | 670 | 0 | 0 | 34,951 | 8:00 AM | 774 |
| Avenue M (![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 5,286 | 6,510 | 3,791 | 1,494 | 0 | 0 | 15,503 | 8:00 AM | 738 |
| 15 St-Prospect Park (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 5,278 | 7,058 | 415 | 4,864 | 3 | 3 | 25,502 | 5:00 PM | 683 |
| Fresh Pond Rd (![M](/src/mta_od_data/bullets/M.svg)) | Inbound | 5,252 | 6,598 | 5,042 | 210 | 0 | 0 | 3,344 | 7:00 AM | 859 |
| New Utrecht Av (![N](/src/mta_od_data/bullets/N.svg)) | Manhattan | 5,221 | 6,149 | 3,635 | 1,586 | 2,746 | 2,746 | 22,173 | 7:00 AM | 666 |
| Avenue M (![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 5,211 | 6,420 | 1,504 | 3,707 | 0 | 0 | 20,915 | 5:00 PM | 553 |
| Ozone Park-Lefferts Blvd (![A](/src/mta_od_data/bullets/A.svg)) | Last Stop | 5,210 | 7,998 | 0 | 5,210 | 0 | 0 | 0 | 5:00 PM | 867 |
| Clinton-Washington Avs (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 5,202 | 5,804 | 2,938 | 2,264 | 0 | 0 | 26,145 | 8:00 AM | 656 |
| Prospect Av (![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 5,195 | 6,451 | 1,027 | 4,168 | 22 | 22 | 36,525 | 5:00 PM | 679 |
| Fort Hamilton Pkwy (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 5,175 | 6,546 | 207 | 4,968 | 0 | 0 | 20,949 | 5:00 PM | 687 |
| 18 Av (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 5,173 | 6,825 | 4,668 | 505 | 0 | 0 | 15,476 | 7:00 AM | 886 |
| Cortelyou Rd (![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 5,170 | 6,720 | 902 | 4,268 | 0 | 0 | 27,482 | 6:00 PM | 619 |
| Lafayette Av (![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 5,165 | 6,013 | 1,900 | 3,265 | 0 | 0 | 28,159 | 5:00 PM | 614 |
| Prospect Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 5,162 | 7,756 | 4,286 | 876 | 0 | 0 | 44,788 | 7:00 AM | 667 |
| Dyckman St (![1](/src/mta_od_data/bullets/1.svg)) | The Bronx | 5,160 | 6,467 | 778 | 4,381 | 0 | 0 | 23,881 | 4:00 PM | 585 |
| Kosciuszko St (![J](/src/mta_od_data/bullets/J.svg)) | Manhattan | 5,157 | 6,281 | 3,956 | 1,201 | 21 | 21 | 20,650 | 8:00 AM | 733 |
| Classon Av (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 5,126 | 6,389 | 2,506 | 2,620 | 0 | 0 | 27,235 | 8:00 AM | 533 |
| Elder Av (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 5,107 | 7,061 | 501 | 4,607 | 0 | 0 | 17,123 | 5:00 PM | 628 |
| Parkside Av (![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 5,081 | 5,828 | 621 | 4,460 | 0 | 0 | 39,028 | 6:00 PM | 645 |
| Fresh Pond Rd (![M](/src/mta_od_data/bullets/M.svg)) | Middle Village | 5,071 | 6,377 | 185 | 4,885 | 0 | 0 | 3,159 | 6:00 PM | 683 |
| Prospect Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 5,068 | 7,647 | 943 | 4,125 | 0 | 0 | 41,950 | 4:00 PM | 525 |
| 9 Av (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 5,066 | 6,035 | 4,335 | 731 | 0 | 0 | 29,313 | 7:00 AM | 722 |
| New Utrecht Av (![N](/src/mta_od_data/bullets/N.svg)) | Coney Island | 5,059 | 5,948 | 1,342 | 3,717 | 2,467 | 2,467 | 21,835 | 5:00 PM | 536 |
| Kings Hwy (![N](/src/mta_od_data/bullets/N.svg)) | Manhattan | 5,053 | 4,843 | 4,522 | 531 | 0 | 0 | 8,623 | 7:00 AM | 846 |
| 207 St (![1](/src/mta_od_data/bullets/1.svg)) | The Bronx | 5,026 | 6,747 | 672 | 4,354 | 0 | 0 | 20,305 | 4:00 PM | 492 |
| Norwood-205 St (![D](/src/mta_od_data/bullets/D.svg)) | Last Stop | 5,014 | 9,241 | 0 | 5,014 | 0 | 0 | 0 | 5:00 PM | 629 |
| 9 Av (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 5,007 | 5,972 | 747 | 4,260 | 62 | 31 | 28,315 | 5:00 PM | 579 |
| Bedford Park Blvd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Northbound | 5,002 | 7,651 | 124 | 4,878 | 104 | 52 | 4,890 | 5:00 PM | 561 |
| 18 Av (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 4,997 | 6,592 | 461 | 4,536 | 0 | 0 | 15,293 | 5:00 PM | 697 |
| Canal St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 4,996 | 8,128 | 1,024 | 3,972 | 10 | 10 | 26,135 | 8:00 AM | 645 |
| Kingsbridge Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 4,992 | 8,801 | 4,891 | 101 | 0 | 0 | 9,842 | 7:00 AM | 855 |
| Norwood-205 St (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 4,988 | 9,191 | 4,988 | 0 | 0 | 0 | 0 | 7:00 AM | 836 |
| Canal St (![1](/src/mta_od_data/bullets/1.svg)) | Uptown | 4,971 | 8,003 | 3,805 | 1,167 | 10 | 10 | 25,129 | 5:00 PM | 726 |
| 174 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 4,961 | 7,175 | 1,039 | 3,923 | 7 | 7 | 31,770 | 4:00 PM | 544 |
| Pelham Bay Park (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 4,954 | 7,971 | 4,954 | 0 | 0 | 0 | 0 | 7:00 AM | 820 |
| Franklin Av (![S](/src/mta_od_data/bullets/S.svg)) | Prospect Park | 4,945 | 6,713 | 4,945 | 0 | 3,673 | 3,673 | 0 | 5:00 PM | 493 |
| Kosciuszko St (![J](/src/mta_od_data/bullets/J.svg)) | Outbound | 4,936 | 6,026 | 1,221 | 3,715 | 21 | 21 | 19,689 | 6:00 PM | 597 |
| Castle Hill Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 4,927 | 7,197 | 4,557 | 370 | 0 | 0 | 14,104 | 7:00 AM | 855 |
| Halsey St (![J](/src/mta_od_data/bullets/J.svg)) | Outbound | 4,896 | 6,693 | 1,650 | 3,246 | 40 | 40 | 15,559 | 5:00 PM | 569 |
| Avenue J (![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 4,892 | 6,633 | 1,490 | 3,403 | 0 | 0 | 23,132 | 5:00 PM | 559 |
| West Farms Sq-E Tremont Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 4,865 | 7,910 | 3,769 | 1,096 | 182 | 182 | 31,008 | 7:00 AM | 456 |
| Sterling St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 4,852 | 6,145 | 4,470 | 382 | 0 | 0 | 38,628 | 8:00 AM | 763 |
| Kingsbridge Rd (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Northbound | 4,837 | 8,543 | 116 | 4,721 | 0 | 0 | 9,651 | 5:00 PM | 603 |
| Avenue J (![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 4,835 | 6,558 | 3,427 | 1,408 | 0 | 0 | 17,886 | 8:00 AM | 615 |
| City Hall (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 4,820 | 7,046 | 3,016 | 1,804 | 0 | 0 | 17,980 | 5:00 PM | 553 |
| 207 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 4,815 | 6,432 | 4,301 | 515 | 0 | 0 | 20,930 | 7:00 AM | 563 |
| Kings Hwy (![N](/src/mta_od_data/bullets/N.svg)) | Coney Island | 4,813 | 4,613 | 517 | 4,296 | 49 | 25 | 8,768 | 6:00 PM | 614 |
| Castle Hill Av (![6](/src/mta_od_data/bullets/6.svg)) | Pelham Bay | 4,776 | 6,975 | 380 | 4,396 | 0 | 0 | 13,362 | 5:00 PM | 588 |
| Fulton St (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 4,776 | 5,019 | 2,206 | 2,570 | 0 | 0 | 26,513 | 8:00 AM | 483 |
| 77 St (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 4,772 | 6,178 | 4,726 | 46 | 0 | 0 | 14,908 | 7:00 AM | 793 |
| Morrison Av-Soundview (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 4,754 | 6,774 | 545 | 4,208 | 0 | 0 | 13,415 | 5:00 PM | 582 |
| Rockaway Av (![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 4,753 | 6,513 | 3,474 | 1,278 | 0 | 0 | 12,114 | 8:00 AM | 554 |
| Bay Ridge-95 St (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 4,752 | 6,491 | 4,752 | 0 | 0 | 0 | 0 | 7:00 AM | 754 |
| 62 St (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 4,684 | 5,602 | 2,172 | 2,512 | 2,815 | 2,815 | 24,636 | 7:00 AM | 533 |
| Gun Hill Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 4,681 | 7,664 | 4,226 | 455 | 5 | 5 | 11,962 | 7:00 AM | 678 |
| Ralph Av (![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 4,681 | 6,719 | 3,759 | 922 | 0 | 0 | 14,667 | 8:00 AM | 592 |
| Van Cortlandt Park-242 St (![1](/src/mta_od_data/bullets/1.svg)) | Manhattan | 4,678 | 7,439 | 4,678 | 0 | 0 | 0 | 0 | 7:00 AM | 822 |
| West Farms Sq-E Tremont Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 4,663 | 7,610 | 1,123 | 3,540 | 182 | 182 | 29,268 | 4:00 PM | 463 |
| 138 St-Grand Concourse (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 4,633 | 5,352 | 2,602 | 2,031 | 1,151 | 953 | 82,612 | 4:00 PM | 426 |
| Sterling St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Flatbush | 4,616 | 5,847 | 371 | 4,245 | 0 | 0 | 36,402 | 6:00 PM | 594 |
| 176 St (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 4,612 | 6,248 | 4,015 | 598 | 0 | 0 | 37,662 | 7:00 AM | 612 |
| Briarwood (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Jamaica | 4,592 | 5,844 | 620 | 3,972 | 320 | 320 | 37,552 | 6:00 PM | 549 |
| Rector St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Uptown | 4,572 | 7,515 | 2,873 | 1,699 | 0 | 0 | 17,406 | 8:00 AM | 592 |
| Lafayette Av (![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 4,562 | 5,322 | 2,896 | 1,666 | 0 | 0 | 30,583 | 8:00 AM | 599 |
| Myrtle-Willoughby Avs (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 4,560 | 6,488 | 1,918 | 2,642 | 0 | 0 | 26,870 | 5:00 PM | 464 |
| Myrtle-Willoughby Avs (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 4,558 | 6,475 | 2,701 | 1,858 | 0 | 0 | 28,799 | 8:00 AM | 515 |
| Pelham Bay Park (![6](/src/mta_od_data/bullets/6.svg)) | Last Stop | 4,551 | 7,324 | 0 | 4,551 | 0 | 0 | 0 | 5:00 PM | 604 |
| 36 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 4,536 | 6,865 | 1,663 | 2,873 | 961 | 517 | 45,426 | 10:00 PM | 452 |
| 238 St (![1](/src/mta_od_data/bullets/1.svg)) | Van Cortlandt | 4,531 | 5,380 | 58 | 4,473 | 94 | 47 | 4,270 | 5:00 PM | 631 |
| Franklin Av (![S](/src/mta_od_data/bullets/S.svg)) | Last Stop | 4,521 | 6,041 | 0 | 4,521 | 3,589 | 3,589 | 0 | 8:00 AM | 373 |
| Classon Av (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 4,512 | 5,636 | 2,405 | 2,107 | 0 | 0 | 26,004 | 8:00 AM | 523 |
| Bedford Park Blvd (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 4,509 | 5,962 | 4,406 | 102 | 0 | 0 | 11,101 | 3:00 PM | 596 |
| 77 St (![R](/src/mta_od_data/bullets/R.svg)) | Bay Ridge | 4,506 | 5,836 | 47 | 4,459 | 0 | 0 | 13,957 | 6:00 PM | 589 |
| Gun Hill Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 4,503 | 7,395 | 539 | 3,965 | 48 | 26 | 11,033 | 4:00 PM | 506 |
| Sutter Av-Rutland Rd (![3](/src/mta_od_data/bullets/3.svg)) | New Lots | 4,486 | 6,355 | 701 | 3,786 | 18 | 18 | 14,905 | 4:00 PM | 492 |
| 170 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 4,472 | 7,687 | 3,857 | 614 | 0 | 0 | 23,999 | 7:00 AM | 560 |
| 183 St (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 4,453 | 6,478 | 4,068 | 384 | 0 | 0 | 28,417 | 7:00 AM | 614 |
| Bay Ridge-95 St (![R](/src/mta_od_data/bullets/R.svg)) | Last Stop | 4,449 | 6,079 | 0 | 4,449 | 0 | 0 | 0 | 5:00 PM | 583 |
| Broadway (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 4,445 | 5,403 | 1,515 | 2,930 | 0 | 0 | 28,441 | 8:00 AM | 469 |
| Jackson Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 4,408 | 5,876 | 3,656 | 752 | 0 | 0 | 48,323 | 8:00 AM | 573 |
| 18 Av (![N](/src/mta_od_data/bullets/N.svg)) | Manhattan | 4,397 | 4,035 | 3,749 | 648 | 0 | 0 | 20,010 | 7:00 AM | 615 |
| New Lots Av (![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 4,386 | 6,000 | 4,386 | 0 | 85 | 85 | 0 | 7:00 AM | 680 |
| Grant Av (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 4,384 | 6,452 | 3,977 | 407 | 77 | 77 | 32,573 | 7:00 AM | 697 |
| 238 St (![1](/src/mta_od_data/bullets/1.svg)) | Manhattan | 4,380 | 5,160 | 4,372 | 8 | 0 | 0 | 4,670 | 7:00 AM | 625 |
| Jamaica-Van Wyck (![E](/src/mta_od_data/bullets/E.svg)) | Manhattan | 4,367 | 5,220 | 3,611 | 756 | 22 | 22 | 45,426 | 7:00 AM | 590 |
| Jackson Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 4,349 | 5,814 | 797 | 3,552 | 0 | 0 | 45,278 | 4:00 PM | 442 |
| Bedford Park Blvd (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 4,342 | 5,744 | 98 | 4,243 | 0 | 0 | 10,902 | 4:00 PM | 437 |
| Far Rockaway-Mott Av (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 4,339 | 7,493 | 4,339 | 0 | 0 | 0 | 0 | 7:00 AM | 533 |
| 138 St-Grand Concourse (![4](/src/mta_od_data/bullets/4.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 4,328 | 4,955 | 1,925 | 2,403 | 878 | 816 | 77,261 | 3:00 PM | 381 |
| Van Cortlandt Park-242 St (![1](/src/mta_od_data/bullets/1.svg)) | Last Stop | 4,328 | 6,885 | 0 | 4,328 | 0 | 0 | 0 | 5:00 PM | 654 |
| City Hall (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 4,314 | 6,327 | 1,528 | 2,786 | 0 | 0 | 18,927 | 5:00 PM | 436 |
| Hunters Point Av (![7](/src/mta_od_data/bullets/7.svg)) | Manhattan | 4,311 | 7,625 | 3,163 | 1,148 | 0 | 0 | 77,656 | 4:00 PM | 583 |
| Woodhaven Blvd (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 4,292 | 5,122 | 2,366 | 1,926 | 73 | 58 | 18,443 | 7:00 AM | 482 |
| Howard Beach-JFK (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 4,279 | 4,143 | 3,941 | 338 | 437 | 437 | 10,023 | 5:00 PM | 344 |
| 18 Av (![N](/src/mta_od_data/bullets/N.svg)) | Coney Island | 4,264 | 3,927 | 628 | 3,635 | 0 | 0 | 19,542 | 5:00 PM | 539 |
| Rector St (![R](/src/mta_od_data/bullets/R.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Downtown | 4,247 | 6,966 | 1,618 | 2,629 | 0 | 0 | 17,491 | 5:00 PM | 485 |
| Saratoga Av (![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 4,238 | 5,865 | 3,599 | 639 | 107 | 107 | 14,305 | 7:00 AM | 681 |
| 20 Av (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 4,237 | 5,497 | 3,822 | 415 | 0 | 0 | 12,158 | 7:00 AM | 657 |
| Wilson Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 4,232 | 5,007 | 3,065 | 1,168 | 0 | 0 | 30,034 | 8:00 AM | 513 |
| 71 St (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 4,231 | 6,168 | 3,603 | 628 | 0 | 0 | 23,545 | 7:00 AM | 703 |
| 176 St (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 4,229 | 5,733 | 574 | 3,655 | 0 | 0 | 35,060 | 5:00 PM | 449 |
| 183 St (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 4,201 | 6,119 | 383 | 3,818 | 0 | 0 | 27,104 | 4:00 PM | 494 |
| 71 St (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 4,184 | 6,098 | 645 | 3,539 | 0 | 0 | 23,063 | 5:00 PM | 551 |
| Rockaway Av (![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 4,180 | 5,740 | 3,198 | 982 | 353 | 353 | 11,746 | 7:00 AM | 645 |
| Ralph Av (![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 4,179 | 6,008 | 772 | 3,407 | 0 | 0 | 13,319 | 6:00 PM | 460 |
| Grant Av (![A](/src/mta_od_data/bullets/A.svg)) | Queens | 4,164 | 6,157 | 397 | 3,767 | 77 | 77 | 29,926 | 5:00 PM | 512 |
| Lorimer St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Outbound | 4,150 | 6,364 | 2,362 | 1,788 | 76 | 38 | 32,796 | 8:00 AM | 676 |
| 20 Av (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 4,141 | 5,370 | 402 | 3,739 | 0 | 0 | 12,016 | 5:00 PM | 588 |
| Smith-9 Sts (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Northbound | 4,141 | 5,395 | 3,228 | 912 | 48 | 48 | 46,941 | 4:00 PM | 408 |
| Smith-9 Sts (![F](/src/mta_od_data/bullets/F.svg) ![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 4,141 | 5,400 | 920 | 3,221 | 48 | 48 | 44,145 | 5:00 PM | 359 |
| 170 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Northbound | 4,122 | 7,104 | 540 | 3,582 | 0 | 0 | 24,482 | 5:00 PM | 408 |
| Lorimer St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Manhattan | 4,122 | 6,298 | 1,749 | 2,373 | 164 | 82 | 29,003 | 5:00 PM | 606 |
| Botanic Garden (![S](/src/mta_od_data/bullets/S.svg)) | Prospect Park | 4,112 | 5,499 | 1,544 | 2,568 | 2,769 | 2,769 | 2,955 | 8:00 AM | 389 |
| Woodhaven Blvd (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Jamaica | 4,096 | 4,905 | 1,877 | 2,219 | 47 | 44 | 18,022 | 5:00 PM | 399 |
| Broadway (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 4,095 | 4,924 | 2,774 | 1,320 | 0 | 0 | 30,642 | 8:00 AM | 398 |
| 62 St (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 4,093 | 4,907 | 2,374 | 1,719 | 2,399 | 2,399 | 24,269 | 4:00 PM | 398 |
| Brook Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 4,084 | 6,386 | 3,377 | 707 | 0 | 0 | 34,477 | 7:00 AM | 527 |
| Hunters Point Av (![7](/src/mta_od_data/bullets/7.svg)) | Outbound | 4,076 | 7,236 | 1,011 | 3,064 | 0 | 0 | 85,969 | 8:00 AM | 535 |
| Knickerbocker Av (![M](/src/mta_od_data/bullets/M.svg)) | Inbound | 4,067 | 5,389 | 2,717 | 1,351 | 0 | 0 | 12,325 | 8:00 AM | 508 |
| Forest Av (![M](/src/mta_od_data/bullets/M.svg)) | Inbound | 4,046 | 4,765 | 3,928 | 118 | 0 | 0 | 8,267 | 7:00 AM | 615 |
| 103 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 4,030 | 5,278 | 857 | 3,173 | 1 | 1 | 27,936 | 5:00 PM | 410 |
| 103 St (![B](/src/mta_od_data/bullets/B.svg) ![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 4,019 | 5,274 | 3,168 | 852 | 1 | 1 | 28,017 | 8:00 AM | 570 |
| 20 Av (![N](/src/mta_od_data/bullets/N.svg)) | Manhattan | 4,000 | 4,192 | 3,524 | 477 | 0 | 0 | 17,135 | 7:00 AM | 578 |
| Jamaica-Van Wyck (![E](/src/mta_od_data/bullets/E.svg)) | Jamaica | 3,999 | 4,791 | 629 | 3,370 | 22 | 22 | 38,024 | 4:00 PM | 456 |
| Rockaway Av (![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 3,966 | 5,464 | 956 | 3,010 | 0 | 0 | 11,082 | 5:00 PM | 404 |
| Wilson Av (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 3,966 | 4,671 | 1,009 | 2,957 | 0 | 0 | 27,824 | 6:00 PM | 388 |
| W 8 St-NY Aquarium (![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 3,962 | 4,998 | 3,794 | 168 | 1,631 | 1,631 | 12,866 | 4:00 PM | 358 |
| Marble Hill-225 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 3,953 | 5,608 | 3,782 | 170 | 0 | 0 | 16,055 | 7:00 AM | 548 |
| W 8 St-NY Aquarium (![F](/src/mta_od_data/bullets/F.svg) ![Q](/src/mta_od_data/bullets/Q.svg)) | Coney Island | 3,939 | 4,975 | 130 | 3,809 | 1,631 | 1,631 | 11,453 | 5:00 PM | 357 |
| Neck Rd (![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 3,921 | 4,915 | 3,317 | 604 | 0 | 0 | 11,731 | 7:00 AM | 658 |
| Bergen St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Outbound | 3,912 | 4,253 | 700 | 3,212 | 9 | 9 | 40,187 | 6:00 PM | 548 |
| Beverly Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 3,911 | 4,703 | 3,748 | 163 | 0 | 0 | 21,715 | 7:00 AM | 643 |
| Westchester Sq-E Tremont Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 3,908 | 6,909 | 3,684 | 223 | 0 | 0 | 9,143 | 7:00 AM | 433 |
| Marble Hill-225 St (![1](/src/mta_od_data/bullets/1.svg)) | The Bronx | 3,886 | 5,511 | 157 | 3,730 | 0 | 0 | 15,638 | 5:00 PM | 460 |
| Eastern Pkwy (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Outbound | 3,882 | 4,418 | 715 | 3,167 | 180 | 176 | 33,954 | 6:00 PM | 493 |
| Eastern Pkwy (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 3,869 | 4,406 | 3,056 | 813 | 171 | 171 | 32,212 | 8:00 AM | 590 |
| Forest Av (![M](/src/mta_od_data/bullets/M.svg)) | Middle Village | 3,868 | 4,557 | 108 | 3,761 | 0 | 0 | 7,937 | 5:00 PM | 543 |
| Bowery (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Downtown | 3,836 | 4,969 | 1,590 | 2,247 | 0 | 0 | 25,009 | 8:00 AM | 303 |
| Bergen St (![2](/src/mta_od_data/bullets/2.svg) ![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 3,812 | 4,162 | 3,148 | 664 | 9 | 9 | 38,185 | 8:00 AM | 711 |
| Botanic Garden (![S](/src/mta_od_data/bullets/S.svg)) | Franklin Av | 3,792 | 5,009 | 2,519 | 1,273 | 2,552 | 2,552 | 2,502 | 8:00 AM | 322 |
| Mt Eden Av (![4](/src/mta_od_data/bullets/4.svg)) | Manhattan | 3,791 | 5,576 | 3,239 | 552 | 0 | 0 | 41,125 | 7:00 AM | 533 |
| Fort Hamilton Pkwy (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 3,789 | 4,401 | 2,790 | 999 | 0 | 0 | 27,254 | 8:00 AM | 444 |
| Westchester Sq-E Tremont Av (![6](/src/mta_od_data/bullets/6.svg)) | Pelham Bay | 3,778 | 6,674 | 212 | 3,566 | 0 | 0 | 8,580 | 8:00 AM | 355 |
| Brook Av (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 3,772 | 5,897 | 706 | 3,066 | 0 | 0 | 30,268 | 5:00 PM | 363 |
| New Lots Av (![3](/src/mta_od_data/bullets/3.svg)) | Last Stop | 3,763 | 5,147 | 0 | 3,763 | 85 | 85 | 0 | 5:00 PM | 429 |
| Fort Hamilton Pkwy (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 3,759 | 4,367 | 1,002 | 2,757 | 0 | 0 | 26,250 | 5:00 PM | 350 |
| 20 Av (![N](/src/mta_od_data/bullets/N.svg)) | Coney Island | 3,752 | 3,934 | 463 | 3,289 | 0 | 0 | 16,882 | 5:00 PM | 435 |
| Saratoga Av (![3](/src/mta_od_data/bullets/3.svg)) | New Lots | 3,711 | 5,154 | 610 | 3,101 | 107 | 107 | 12,505 | 6:00 PM | 420 |
| 163 St-Amsterdam Av (![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 3,705 | 5,250 | 3,023 | 682 | 0 | 0 | 8,504 | 7:00 AM | 414 |
| E 149 St (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 3,698 | 5,109 | 3,122 | 576 | 0 | 0 | 29,372 | 7:00 AM | 563 |
| 190 St (![A](/src/mta_od_data/bullets/A.svg)) | Downtown | 3,681 | 5,462 | 3,498 | 183 | 0 | 0 | 12,676 | 8:00 AM | 598 |
| 190 St (![A](/src/mta_od_data/bullets/A.svg)) | Uptown | 3,680 | 5,451 | 148 | 3,532 | 0 | 0 | 12,345 | 6:00 PM | 435 |
| 80 St (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 3,672 | 5,035 | 3,251 | 421 | 90 | 90 | 29,729 | 7:00 AM | 546 |
| St Lawrence Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 3,661 | 4,839 | 3,041 | 620 | 0 | 0 | 13,860 | 7:00 AM | 534 |
| Sutphin Blvd (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 3,656 | 4,711 | 3,339 | 316 | 0 | 0 | 25,534 | 7:00 AM | 469 |
| Beverly Rd (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Flatbush | 3,652 | 4,394 | 166 | 3,486 | 0 | 0 | 20,399 | 6:00 PM | 471 |
| 174-175 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 3,646 | 5,670 | 3,125 | 521 | 0 | 0 | 21,487 | 7:00 AM | 361 |
| 182-183 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 3,638 | 5,433 | 3,294 | 345 | 0 | 0 | 15,046 | 7:00 AM | 466 |
| Neck Rd (![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 3,618 | 4,538 | 614 | 3,004 | 0 | 0 | 16,523 | 5:00 PM | 497 |
| Far Rockaway-Mott Av (![A](/src/mta_od_data/bullets/A.svg)) | Last Stop | 3,612 | 6,240 | 0 | 3,612 | 0 | 0 | 0 | 5:00 PM | 401 |
| Central Av (![M](/src/mta_od_data/bullets/M.svg)) | Inbound | 3,603 | 5,111 | 2,732 | 871 | 0 | 0 | 14,171 | 8:00 AM | 561 |
| 39 Av-Dutch Kills (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Astoria | 3,591 | 2,890 | 423 | 3,168 | 0 | 0 | 46,660 | 6:00 PM | 355 |
| Kingston Av (![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 3,579 | 4,998 | 3,137 | 442 | 0 | 0 | 17,239 | 8:00 AM | 432 |
| Middle Village-Metropolitan Av (![M](/src/mta_od_data/bullets/M.svg)) | Inbound | 3,554 | 4,134 | 3,554 | 0 | 0 | 0 | 0 | 7:00 AM | 501 |
| 36 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 3,544 | 5,549 | 2,320 | 1,223 | 73 | 73 | 40,591 | 8:00 AM | 458 |
| 80 St (![A](/src/mta_od_data/bullets/A.svg)) | Outbound | 3,540 | 4,860 | 377 | 3,163 | 90 | 90 | 27,160 | 5:00 PM | 426 |
| E 149 St (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 3,527 | 4,888 | 620 | 2,906 | 0 | 0 | 25,559 | 4:00 PM | 425 |
| Freeman St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 3,527 | 4,807 | 2,984 | 544 | 0 | 0 | 37,463 | 7:00 AM | 503 |
| 25 Av (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 3,523 | 5,451 | 3,167 | 357 | 0 | 0 | 4,572 | 7:00 AM | 626 |
| Mt Eden Av (![4](/src/mta_od_data/bullets/4.svg)) | Northbound | 3,513 | 5,175 | 553 | 2,960 | 0 | 0 | 38,162 | 5:00 PM | 359 |
| 39 Av-Dutch Kills (![N](/src/mta_od_data/bullets/N.svg) ![W](/src/mta_od_data/bullets/W.svg)) | Manhattan | 3,503 | 2,822 | 3,154 | 349 | 0 | 0 | 47,891 | 8:00 AM | 491 |
| Bowery (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Brooklyn | 3,487 | 4,516 | 1,902 | 1,585 | 0 | 0 | 21,722 | 5:00 PM | 396 |
| Sutphin Blvd (![F](/src/mta_od_data/bullets/F.svg)) | Jamaica | 3,482 | 4,498 | 332 | 3,150 | 0 | 0 | 24,710 | 5:00 PM | 386 |
| 25 St (![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 3,478 | 4,357 | 2,646 | 832 | 49 | 49 | 39,194 | 8:00 AM | 445 |
| Freeman St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 3,474 | 4,743 | 571 | 2,904 | 0 | 0 | 35,122 | 5:00 PM | 380 |
| Broad Channel (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Rockaways | 3,467 | 6,904 | 1,775 | 1,692 | 3,226 | 1,753 | 7,641 | 3:00 PM | 281 |
| Crescent St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Outbound | 3,445 | 4,787 | 896 | 2,549 | 13 | 11 | 20,838 | 5:00 PM | 385 |
| Eastchester-Dyre Av (![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 3,443 | 5,499 | 3,443 | 0 | 0 | 0 | 0 | 7:00 AM | 509 |
| Crescent St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 3,436 | 4,761 | 2,524 | 913 | 30 | 19 | 21,510 | 7:00 AM | 451 |
| Avenue U (![N](/src/mta_od_data/bullets/N.svg)) | Manhattan | 3,423 | 3,589 | 3,116 | 307 | 0 | 0 | 6,037 | 7:00 AM | 574 |
| 25 Av (![D](/src/mta_od_data/bullets/D.svg)) | Coney Island | 3,409 | 5,272 | 339 | 3,070 | 0 | 0 | 4,651 | 6:00 PM | 451 |
| 65 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Manhattan | 3,409 | 4,223 | 2,003 | 1,406 | 5 | 5 | 30,545 | 7:00 AM | 392 |
| Knickerbocker Av (![M](/src/mta_od_data/bullets/M.svg)) | Middle Village | 3,407 | 4,543 | 1,191 | 2,216 | 0 | 0 | 12,159 | 6:00 PM | 353 |
| Broad Channel (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Inbound | 3,403 | 6,685 | 1,661 | 1,742 | 3,159 | 1,720 | 8,700 | 7:00 AM | 283 |
| President St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Flatbush | 3,400 | 4,434 | 524 | 2,876 | 2 | 1 | 40,123 | 6:00 PM | 403 |
| New Lots Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 3,378 | 5,212 | 3,165 | 213 | 372 | 372 | 14,898 | 7:00 AM | 425 |
| Gun Hill Rd (![5](/src/mta_od_data/bullets/5.svg)) | Eastchester | 3,370 | 4,782 | 67 | 3,303 | 0 | 0 | 5,385 | 5:00 PM | 438 |
| Gun Hill Rd (![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 3,370 | 4,782 | 3,303 | 68 | 0 | 0 | 5,661 | 7:00 AM | 547 |
| New Lots Av (![L](/src/mta_od_data/bullets/L.svg)) | Canarsie | 3,370 | 5,202 | 209 | 3,161 | 372 | 372 | 13,760 | 5:00 PM | 390 |
| Beverley Rd (![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 3,369 | 3,581 | 2,900 | 469 | 0 | 0 | 27,900 | 8:00 AM | 492 |
| Pennsylvania Av (![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 3,368 | 5,359 | 3,321 | 47 | 260 | 260 | 6,431 | 7:00 AM | 452 |
| Ditmas Av (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 3,364 | 4,496 | 2,680 | 684 | 0 | 0 | 15,458 | 8:00 AM | 473 |
| Middle Village-Metropolitan Av (![M](/src/mta_od_data/bullets/M.svg)) | Last Stop | 3,345 | 3,892 | 0 | 3,345 | 0 | 0 | 0 | 4:00 PM | 384 |
| Rockaway Av (![3](/src/mta_od_data/bullets/3.svg)) | New Lots | 3,326 | 4,553 | 870 | 2,456 | 353 | 353 | 10,659 | 4:00 PM | 325 |
| Wakefield-241 St (![2](/src/mta_od_data/bullets/2.svg)) | Manhattan | 3,314 | 4,917 | 3,314 | 0 | 0 | 0 | 0 | 7:00 AM | 492 |
| Beverley Rd (![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 3,281 | 3,489 | 476 | 2,804 | 0 | 0 | 31,274 | 6:00 PM | 409 |
| Avenue U (![N](/src/mta_od_data/bullets/N.svg)) | Coney Island | 3,258 | 3,413 | 250 | 3,008 | 0 | 0 | 6,277 | 6:00 PM | 394 |
| Eastchester-Dyre Av (![5](/src/mta_od_data/bullets/5.svg)) | Last Stop | 3,251 | 5,194 | 0 | 3,251 | 0 | 0 | 0 | 6:00 PM | 421 |
| Allerton Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 3,250 | 5,663 | 2,958 | 292 | 0 | 0 | 17,674 | 7:00 AM | 529 |
| President St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 3,240 | 4,228 | 2,737 | 503 | 0 | 0 | 42,595 | 8:00 AM | 477 |
| 182-183 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Northbound | 3,210 | 4,809 | 259 | 2,951 | 0 | 0 | 15,796 | 3:00 PM | 331 |
| 25 St (![R](/src/mta_od_data/bullets/R.svg)) | Southbound | 3,186 | 3,980 | 709 | 2,477 | 49 | 49 | 35,074 | 5:00 PM | 357 |
| 75 St-Elderts Ln (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 3,178 | 3,775 | 2,079 | 1,099 | 15 | 15 | 18,417 | 7:00 AM | 354 |
| Allerton Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 3,167 | 5,521 | 283 | 2,884 | 0 | 0 | 16,323 | 6:00 PM | 363 |
| Ditmas Av (![F](/src/mta_od_data/bullets/F.svg)) | Southbound | 3,162 | 4,216 | 654 | 2,508 | 0 | 0 | 13,492 | 6:00 PM | 327 |
| 174-175 Sts (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Northbound | 3,157 | 4,919 | 397 | 2,760 | 0 | 0 | 22,262 | 8:00 AM | 258 |
| 75 St-Elderts Ln (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Jamaica | 3,155 | 3,753 | 1,112 | 2,042 | 15 | 15 | 18,352 | 7:00 AM | 349 |
| Central Av (![M](/src/mta_od_data/bullets/M.svg)) | Middle Village | 3,139 | 4,483 | 754 | 2,385 | 0 | 0 | 13,622 | 6:00 PM | 391 |
| St Lawrence Av (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 3,089 | 4,089 | 418 | 2,672 | 0 | 0 | 11,289 | 5:00 PM | 314 |
| Howard Beach-JFK (![A](/src/mta_od_data/bullets/A.svg)) | Rockaways | 3,080 | 3,315 | 352 | 2,728 | 437 | 437 | 8,981 | 5:00 PM | 287 |
| 163 St-Amsterdam Av (![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 3,071 | 4,353 | 373 | 2,698 | 0 | 0 | 6,201 | 5:00 PM | 332 |
| Pennsylvania Av (![3](/src/mta_od_data/bullets/3.svg)) | New Lots | 3,047 | 4,838 | 49 | 2,998 | 260 | 260 | 5,578 | 5:00 PM | 339 |
| Wakefield-241 St (![2](/src/mta_od_data/bullets/2.svg)) | Last Stop | 3,042 | 4,514 | 0 | 3,042 | 0 | 0 | 0 | 4:00 PM | 326 |
| Buhre Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 3,024 | 4,299 | 2,941 | 84 | 0 | 0 | 4,870 | 7:00 AM | 641 |
| Kingston Av (![3](/src/mta_od_data/bullets/3.svg)) | Outbound | 3,021 | 4,236 | 452 | 2,569 | 0 | 0 | 18,824 | 5:00 PM | 361 |
| 18 Av (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 3,020 | 4,139 | 2,350 | 670 | 0 | 0 | 13,793 | 7:00 AM | 418 |
| Avenue H (![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 3,014 | 3,928 | 2,240 | 774 | 0 | 0 | 20,540 | 8:00 AM | 427 |
| 85 St-Forest Pkwy (![J](/src/mta_od_data/bullets/J.svg)) | Manhattan | 2,969 | 5,478 | 1,693 | 1,276 | 19 | 19 | 18,066 | 7:00 AM | 369 |
| 50 St (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 2,965 | 3,589 | 1,891 | 1,073 | 0 | 0 | 26,362 | 8:00 AM | 376 |
| Avenue H (![Q](/src/mta_od_data/bullets/Q.svg)) | Southbound | 2,955 | 3,855 | 770 | 2,185 | 0 | 0 | 25,765 | 6:00 PM | 286 |
| Flushing Av (![G](/src/mta_od_data/bullets/G.svg)) | Southbound | 2,932 | 2,797 | 1,244 | 1,688 | 0 | 0 | 28,268 | 8:00 AM | 294 |
| 18 Av (![F](/src/mta_od_data/bullets/F.svg)) | Southbound | 2,911 | 3,987 | 630 | 2,282 | 0 | 0 | 11,865 | 5:00 PM | 309 |
| 233 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 2,909 | 5,192 | 2,856 | 53 | 0 | 0 | 5,438 | 7:00 AM | 389 |
| 65 St (![M](/src/mta_od_data/bullets/M.svg) ![R](/src/mta_od_data/bullets/R.svg)) | Outbound | 2,898 | 3,604 | 1,195 | 1,703 | 5 | 5 | 36,088 | 4:00 PM | 275 |
| Buhre Av (![6](/src/mta_od_data/bullets/6.svg)) | Pelham Bay | 2,889 | 4,100 | 61 | 2,828 | 0 | 0 | 4,490 | 5:00 PM | 400 |
| 50 St (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 2,870 | 3,477 | 1,071 | 1,799 | 0 | 0 | 25,453 | 5:00 PM | 276 |
| 75 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 2,845 | 3,954 | 2,428 | 416 | 27 | 27 | 49,297 | 8:00 AM | 463 |
| 85 St-Forest Pkwy (![J](/src/mta_od_data/bullets/J.svg)) | Jamaica | 2,832 | 5,241 | 1,225 | 1,607 | 19 | 19 | 17,730 | 5:00 PM | 269 |
| 75 Av (![E](/src/mta_od_data/bullets/E.svg) ![F](/src/mta_od_data/bullets/F.svg)) | Jamaica | 2,814 | 3,922 | 382 | 2,432 | 27 | 27 | 48,971 | 5:00 PM | 371 |
| Flushing Av (![G](/src/mta_od_data/bullets/G.svg)) | Queens | 2,814 | 2,676 | 1,638 | 1,176 | 0 | 0 | 30,324 | 5:00 PM | 264 |
| 233 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 2,804 | 5,007 | 47 | 2,758 | 0 | 0 | 5,034 | 4:00 PM | 316 |
| Chauncey St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 2,753 | 3,972 | 1,515 | 1,238 | 14 | 14 | 16,344 | 8:00 AM | 278 |
| Nostrand Av (![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 2,740 | 4,340 | 2,070 | 670 | 0 | 0 | 19,706 | 8:00 AM | 380 |
| Van Siclen Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 2,650 | 3,020 | 2,105 | 545 | 3 | 3 | 23,596 | 7:00 AM | 410 |
| Pelham Pkwy (![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 2,639 | 3,755 | 2,461 | 178 | 0 | 0 | 8,786 | 7:00 AM | 498 |
| Sutter Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 2,632 | 4,109 | 2,017 | 615 | 307 | 307 | 21,426 | 7:00 AM | 306 |
| Van Siclen Av (![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 2,627 | 3,412 | 2,360 | 267 | 3 | 3 | 6,292 | 7:00 AM | 432 |
| Intervale Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 2,626 | 3,521 | 2,142 | 484 | 0 | 0 | 43,522 | 7:00 AM | 328 |
| Nostrand Av (![3](/src/mta_od_data/bullets/3.svg)) | Outbound | 2,622 | 4,172 | 795 | 1,828 | 0 | 0 | 20,598 | 5:00 PM | 335 |
| Ocean Pkwy (![Q](/src/mta_od_data/bullets/Q.svg)) | Manhattan | 2,594 | 3,615 | 2,184 | 409 | 0 | 0 | 10,751 | 7:00 AM | 289 |
| Van Siclen Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Outbound | 2,583 | 2,943 | 607 | 1,975 | 3 | 3 | 23,649 | 4:00 PM | 271 |
| Seneca Av (![M](/src/mta_od_data/bullets/M.svg)) | Inbound | 2,570 | 3,561 | 2,452 | 118 | 0 | 0 | 12,077 | 7:00 AM | 401 |
| Pelham Pkwy (![5](/src/mta_od_data/bullets/5.svg)) | Eastchester | 2,556 | 3,660 | 226 | 2,330 | 0 | 0 | 8,462 | 6:00 PM | 322 |
| Sutter Av (![L](/src/mta_od_data/bullets/L.svg)) | Canarsie | 2,538 | 3,960 | 549 | 1,989 | 307 | 307 | 20,566 | 4:00 PM | 228 |
| Longwood Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 2,534 | 3,477 | 1,967 | 567 | 0 | 0 | 27,981 | 7:00 AM | 341 |
| 88 St (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 2,527 | 3,482 | 2,312 | 215 | 96 | 96 | 27,839 | 7:00 AM | 472 |
| Bay 50 St (![D](/src/mta_od_data/bullets/D.svg)) | Coney Island | 2,514 | 3,052 | 527 | 1,987 | 0 | 0 | 3,004 | 7:00 AM | 250 |
| Ocean Pkwy (![Q](/src/mta_od_data/bullets/Q.svg)) | Coney Island | 2,514 | 3,499 | 430 | 2,084 | 0 | 0 | 11,146 | 6:00 PM | 252 |
| Bay 50 St (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 2,509 | 3,044 | 2,018 | 491 | 0 | 0 | 2,911 | 7:00 AM | 366 |
| Harlem-148 St (![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 2,487 | 4,027 | 2,487 | 0 | 0 | 0 | 0 | 7:00 AM | 366 |
| Intervale Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 2,487 | 3,344 | 498 | 1,989 | 0 | 0 | 40,903 | 4:00 PM | 244 |
| Kings Hwy (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 2,478 | 3,859 | 2,022 | 456 | 0 | 0 | 8,134 | 7:00 AM | 360 |
| 145 St (![3](/src/mta_od_data/bullets/3.svg)) | Downtown | 2,474 | 3,481 | 2,474 | 0 | 0 | 0 | 2,487 | 7:00 AM | 375 |
| 88 St (![A](/src/mta_od_data/bullets/A.svg)) | Outbound | 2,460 | 3,388 | 198 | 2,262 | 96 | 96 | 25,275 | 5:00 PM | 334 |
| Seneca Av (![M](/src/mta_od_data/bullets/M.svg)) | Middle Village | 2,445 | 3,382 | 136 | 2,308 | 0 | 0 | 11,561 | 5:00 PM | 323 |
| 104 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 2,428 | 3,096 | 1,122 | 1,305 | 1 | 1 | 17,972 | 7:00 AM | 211 |
| Hewes St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Outbound | 2,421 | 3,780 | 1,493 | 928 | 26 | 13 | 34,723 | 8:00 AM | 372 |
| East 105 St (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 2,417 | 3,935 | 2,341 | 76 | 24 | 24 | 12,770 | 7:00 AM | 390 |
| Cypress Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 2,383 | 3,840 | 1,999 | 384 | 0 | 0 | 33,185 | 7:00 AM | 293 |
| Van Siclen Av (![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 2,378 | 3,096 | 203 | 2,175 | 3 | 3 | 5,666 | 5:00 PM | 324 |
| 104 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Jamaica | 2,369 | 3,030 | 1,305 | 1,064 | 1 | 1 | 17,936 | 7:00 AM | 276 |
| East 105 St (![L](/src/mta_od_data/bullets/L.svg)) | Canarsie | 2,369 | 3,841 | 87 | 2,283 | 80 | 52 | 11,686 | 5:00 PM | 255 |
| Longwood Av (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 2,368 | 3,271 | 521 | 1,847 | 0 | 0 | 24,332 | 4:00 PM | 220 |
| Shepherd Av (![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 2,368 | 3,839 | 1,983 | 385 | 1 | 1 | 4,576 | 7:00 AM | 313 |
| Atlantic Av (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 2,335 | 1,881 | 1,786 | 549 | 123 | 123 | 22,895 | 7:00 AM | 359 |
| 145 St (![3](/src/mta_od_data/bullets/3.svg)) | Harlem | 2,329 | 3,278 | 0 | 2,329 | 0 | 0 | 2,282 | 5:00 PM | 256 |
| Baychester Av (![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 2,326 | 4,449 | 2,306 | 20 | 0 | 0 | 3,423 | 7:00 AM | 370 |
| Kings Hwy (![F](/src/mta_od_data/bullets/F.svg)) | Southbound | 2,318 | 3,620 | 391 | 1,928 | 0 | 0 | 6,393 | 6:00 PM | 253 |
| Atlantic Av (![L](/src/mta_od_data/bullets/L.svg)) | Canarsie | 2,311 | 1,876 | 617 | 1,694 | 123 | 123 | 21,938 | 4:00 PM | 219 |
| Morris Park (![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 2,305 | 2,890 | 2,223 | 82 | 0 | 0 | 11,165 | 7:00 AM | 478 |
| Nereid Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 2,296 | 3,903 | 2,236 | 60 | 120 | 60 | 3,254 | 6:00 AM | 397 |
| Avenue N (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 2,295 | 3,344 | 1,944 | 351 | 0 | 0 | 11,335 | 8:00 AM | 368 |
| 225 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 2,292 | 4,189 | 2,220 | 72 | 0 | 0 | 8,221 | 7:00 AM | 369 |
| Harlem-148 St (![3](/src/mta_od_data/bullets/3.svg)) | Last Stop | 2,282 | 3,697 | 0 | 2,282 | 0 | 0 | 0 | 5:00 PM | 259 |
| Bushwick Av-Aberdeen St (![L](/src/mta_od_data/bullets/L.svg)) | Manhattan | 2,271 | 2,438 | 1,680 | 591 | 0 | 0 | 29,522 | 7:00 AM | 251 |
| Avenue X (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 2,250 | 2,942 | 1,834 | 416 | 0 | 0 | 5,663 | 7:00 AM | 342 |
| Baychester Av (![5](/src/mta_od_data/bullets/5.svg)) | Eastchester | 2,250 | 4,305 | 25 | 2,225 | 5 | 2 | 3,226 | 6:00 PM | 293 |
| Chauncey St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Outbound | 2,241 | 3,248 | 1,000 | 1,241 | 14 | 14 | 16,342 | 6:00 PM | 229 |
| Norwood Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Outbound | 2,238 | 3,639 | 452 | 1,786 | 55 | 55 | 21,596 | 5:00 PM | 261 |
| Avenue P (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 2,237 | 2,888 | 1,883 | 354 | 0 | 0 | 9,803 | 8:00 AM | 384 |
| 21 St (![G](/src/mta_od_data/bullets/G.svg)) | Brooklyn | 2,233 | 2,429 | 1,568 | 665 | 0 | 0 | 30,710 | 5:00 PM | 268 |
| Hewes St (![J](/src/mta_od_data/bullets/J.svg) ![M](/src/mta_od_data/bullets/M.svg)) | Manhattan | 2,223 | 3,460 | 858 | 1,366 | 31 | 16 | 30,853 | 6:00 PM | 325 |
| 111 St (![J](/src/mta_od_data/bullets/J.svg)) | Manhattan | 2,215 | 1,389 | 1,058 | 1,157 | 6 | 6 | 18,321 | 7:00 AM | 212 |
| Norwood Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 2,211 | 3,580 | 1,750 | 461 | 55 | 55 | 21,583 | 7:00 AM | 345 |
| 155 St (![C](/src/mta_od_data/bullets/C.svg)) | Downtown | 2,207 | 3,230 | 1,895 | 313 | 0 | 0 | 11,214 | 7:00 AM | 250 |
| Cypress Av (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 2,190 | 3,527 | 357 | 1,833 | 0 | 0 | 29,140 | 7:00 AM | 194 |
| 219 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 2,178 | 3,753 | 2,077 | 102 | 0 | 0 | 10,339 | 7:00 AM | 414 |
| Liberty Av (![C](/src/mta_od_data/bullets/C.svg)) | Manhattan | 2,174 | 3,216 | 1,984 | 190 | 1 | 1 | 8,462 | 7:00 AM | 263 |
| 121 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 2,166 | 2,698 | 1,202 | 964 | 44 | 44 | 18,279 | 8:00 AM | 208 |
| 225 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 2,156 | 3,939 | 69 | 2,087 | 0 | 0 | 7,723 | 4:00 PM | 261 |
| Morris Park (![5](/src/mta_od_data/bullets/5.svg)) | Eastchester | 2,146 | 2,690 | 78 | 2,068 | 0 | 0 | 10,714 | 6:00 PM | 310 |
| Avenue P (![F](/src/mta_od_data/bullets/F.svg)) | Southbound | 2,143 | 2,775 | 322 | 1,821 | 0 | 0 | 7,999 | 5:00 PM | 285 |
| 155 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | Downtown | 2,133 | 3,772 | 1,466 | 667 | 0 | 0 | 41,692 | 8:00 AM | 255 |
| 86 St (![N](/src/mta_od_data/bullets/N.svg)) | Manhattan | 2,128 | 2,517 | 1,872 | 256 | 2 | 1 | 4,472 | 7:00 AM | 290 |
| Avenue N (![F](/src/mta_od_data/bullets/F.svg)) | Southbound | 2,126 | 3,103 | 308 | 1,818 | 0 | 0 | 9,512 | 5:00 PM | 257 |
| Liberty Av (![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 2,119 | 3,144 | 191 | 1,927 | 1 | 1 | 7,650 | 5:00 PM | 229 |
| Cleveland St (![J](/src/mta_od_data/bullets/J.svg)) | Outbound | 2,102 | 3,607 | 555 | 1,548 | 17 | 17 | 22,362 | 5:00 PM | 197 |
| Van Siclen Av (![3](/src/mta_od_data/bullets/3.svg)) | Manhattan | 2,091 | 3,309 | 2,091 | 0 | 202 | 202 | 4,386 | 7:00 AM | 332 |
| 215 St (![1](/src/mta_od_data/bullets/1.svg)) | The Bronx | 2,083 | 2,041 | 237 | 1,846 | 0 | 0 | 19,131 | 3:00 PM | 200 |
| Cleveland St (![J](/src/mta_od_data/bullets/J.svg)) | Manhattan | 2,081 | 3,560 | 1,543 | 538 | 17 | 17 | 22,624 | 7:00 AM | 301 |
| 86 St (![N](/src/mta_od_data/bullets/N.svg)) | Coney Island | 2,066 | 2,434 | 266 | 1,800 | 97 | 48 | 4,727 | 5:00 PM | 212 |
| Avenue X (![F](/src/mta_od_data/bullets/F.svg)) | Coney Island | 2,060 | 2,702 | 325 | 1,735 | 0 | 0 | 3,972 | 5:00 PM | 225 |
| 155 St (![B](/src/mta_od_data/bullets/B.svg) ![D](/src/mta_od_data/bullets/D.svg)) | The Bronx | 2,050 | 3,639 | 668 | 1,382 | 0 | 0 | 39,079 | 3:00 PM | 180 |
| 111 St (![J](/src/mta_od_data/bullets/J.svg)) | Jamaica | 2,049 | 1,286 | 1,097 | 951 | 6 | 6 | 18,141 | 7:00 AM | 205 |
| Nereid Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 2,048 | 3,513 | 4 | 2,044 | 9 | 4 | 3,037 | 5:00 PM | 253 |
| Burke Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 2,047 | 3,667 | 1,913 | 134 | 0 | 0 | 16,053 | 7:00 AM | 327 |
| 121 St (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Jamaica | 2,003 | 2,490 | 894 | 1,109 | 44 | 44 | 18,320 | 6:00 PM | 196 |
| 215 St (![1](/src/mta_od_data/bullets/1.svg)) | Downtown | 1,982 | 1,937 | 1,795 | 187 | 0 | 0 | 19,650 | 7:00 AM | 299 |
| Shepherd Av (![C](/src/mta_od_data/bullets/C.svg)) | Outbound | 1,953 | 3,169 | 186 | 1,766 | 1 | 1 | 4,102 | 5:00 PM | 232 |
| 219 St (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 1,943 | 3,341 | 91 | 1,852 | 0 | 0 | 9,719 | 5:00 PM | 228 |
| Bronx Park East (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Manhattan | 1,933 | 2,885 | 1,665 | 268 | 0 | 0 | 23,968 | 7:00 AM | 341 |
| 155 St (![C](/src/mta_od_data/bullets/C.svg)) | Uptown | 1,931 | 2,828 | 201 | 1,730 | 0 | 0 | 8,698 | 5:00 PM | 192 |
| Bushwick Av-Aberdeen St (![L](/src/mta_od_data/bullets/L.svg)) | Outbound | 1,897 | 2,025 | 388 | 1,509 | 0 | 0 | 27,324 | 6:00 PM | 191 |
| Zerega Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 1,889 | 2,864 | 1,768 | 122 | 0 | 0 | 12,706 | 7:00 AM | 335 |
| Burke Av (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 1,867 | 3,327 | 92 | 1,775 | 0 | 0 | 14,832 | 6:00 PM | 227 |
| Van Siclen Av (![3](/src/mta_od_data/bullets/3.svg)) | New Lots | 1,864 | 2,939 | 0 | 1,864 | 202 | 202 | 3,763 | 4:00 PM | 242 |
| Bronx Park East (![2](/src/mta_od_data/bullets/2.svg) ![5](/src/mta_od_data/bullets/5.svg)) | Northbound | 1,838 | 2,736 | 246 | 1,591 | 0 | 0 | 22,463 | 5:00 PM | 233 |
| 111 St (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 1,834 | 2,970 | 1,834 | 0 | 0 | 0 | 5,473 | 7:00 AM | 388 |
| Zerega Av (![6](/src/mta_od_data/bullets/6.svg)) | Pelham Bay | 1,814 | 2,744 | 109 | 1,705 | 0 | 0 | 12,038 | 5:00 PM | 209 |
| Alabama Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Outbound | 1,797 | 2,423 | 951 | 847 | 7 | 7 | 26,130 | 4:00 PM | 174 |
| Beach 67 St (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 1,785 | 3,782 | 1,595 | 189 | 0 | 0 | 7,022 | 7:00 AM | 229 |
| 111 St (![A](/src/mta_od_data/bullets/A.svg)) | Ozone Park | 1,779 | 2,883 | 0 | 1,779 | 0 | 0 | 5,210 | 6:00 PM | 289 |
| Avenue U (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 1,767 | 2,197 | 1,430 | 337 | 0 | 0 | 7,160 | 7:00 AM | 248 |
| E 143 St-St Mary's St (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 1,751 | 1,303 | 1,413 | 338 | 0 | 0 | 32,156 | 8:00 AM | 224 |
| Middletown Rd (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 1,708 | 2,321 | 1,632 | 76 | 0 | 0 | 7,734 | 7:00 AM | 366 |
| Beach 67 St (![A](/src/mta_od_data/bullets/A.svg)) | Far Rockaway | 1,678 | 3,532 | 160 | 1,517 | 0 | 0 | 6,076 | 5:00 PM | 198 |
| E 143 St-St Mary's St (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 1,658 | 1,234 | 314 | 1,345 | 0 | 0 | 28,152 | 7:00 AM | 199 |
| Park Pl (![S](/src/mta_od_data/bullets/S.svg)) | Prospect Park | 1,638 | 2,004 | 1,108 | 530 | 0 | 0 | 4,414 | 8:00 AM | 178 |
| Alabama Av (![J](/src/mta_od_data/bullets/J.svg) ![Z](/src/mta_od_data/bullets/Z.svg)) | Manhattan | 1,617 | 2,174 | 782 | 834 | 30 | 19 | 27,053 | 7:00 AM | 207 |
| 55 St (![D](/src/mta_od_data/bullets/D.svg)) | Manhattan | 1,608 | 2,320 | 1,118 | 490 | 0 | 0 | 26,317 | 8:00 AM | 185 |
| Avenue U (![F](/src/mta_od_data/bullets/F.svg)) | Coney Island | 1,601 | 2,005 | 262 | 1,339 | 0 | 0 | 5,445 | 6:00 PM | 176 |
| Middletown Rd (![6](/src/mta_od_data/bullets/6.svg)) | Pelham Bay | 1,596 | 2,163 | 61 | 1,535 | 0 | 0 | 7,257 | 5:00 PM | 215 |
| 55 St (![D](/src/mta_od_data/bullets/D.svg)) | Southbound | 1,556 | 2,253 | 482 | 1,074 | 0 | 0 | 25,451 | 8:00 AM | 168 |
| 104 St (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 1,522 | 2,053 | 1,489 | 33 | 0 | 0 | 7,274 | 7:00 AM | 276 |
| 104 St (![A](/src/mta_od_data/bullets/A.svg)) | Ozone Park | 1,462 | 1,973 | 36 | 1,426 | 0 | 0 | 6,953 | 5:00 PM | 213 |
| Neptune Av (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 1,461 | 1,825 | 1,020 | 441 | 0 | 0 | 5,059 | 7:00 AM | 201 |
| 21 St (![G](/src/mta_od_data/bullets/G.svg)) | Court Square | 1,435 | 1,550 | 197 | 1,238 | 0 | 0 | 30,683 | 8:00 AM | 177 |
| Whitlock Av (![6](/src/mta_od_data/bullets/6.svg)) | Manhattan | 1,395 | 2,059 | 1,195 | 199 | 0 | 0 | 24,758 | 7:00 AM | 230 |
| Whitlock Av (![6](/src/mta_od_data/bullets/6.svg)) | Northbound | 1,393 | 2,070 | 227 | 1,166 | 0 | 0 | 21,502 | 5:00 PM | 155 |
| Park Pl (![S](/src/mta_od_data/bullets/S.svg)) | Franklin Av | 1,301 | 1,595 | 401 | 900 | 0 | 0 | 4,121 | 6:00 PM | 118 |
| Beach 60 St (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 1,300 | 3,416 | 1,127 | 173 | 0 | 0 | 6,084 | 7:00 AM | 173 |
| Avenue I (![F](/src/mta_od_data/bullets/F.svg)) | Southbound | 1,296 | 2,170 | 362 | 934 | 0 | 0 | 11,560 | 7:00 AM | 143 |
| Avenue I (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 1,279 | 2,143 | 941 | 338 | 0 | 0 | 13,522 | 8:00 AM | 141 |
| Neptune Av (![F](/src/mta_od_data/bullets/F.svg)) | Coney Island | 1,205 | 1,504 | 297 | 908 | 0 | 0 | 3,389 | 5:00 PM | 117 |
| Aqueduct Racetrack (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 1,176 | 3,804 | 563 | 613 | 0 | 0 | 14,075 | 5:00 PM | 114 |
| Beach 60 St (![A](/src/mta_od_data/bullets/A.svg)) | Far Rockaway | 1,173 | 3,065 | 145 | 1,028 | 0 | 0 | 5,209 | 6:00 PM | 124 |
| Beach 25 St (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 1,146 | 2,968 | 1,070 | 76 | 0 | 0 | 4,263 | 7:00 AM | 173 |
| Beach 25 St (![A](/src/mta_od_data/bullets/A.svg)) | Far Rockaway | 1,035 | 2,678 | 68 | 967 | 0 | 0 | 3,544 | 6:00 PM | 121 |
| Cypress Hills (![J](/src/mta_od_data/bullets/J.svg)) | Queens | 993 | 2,437 | 406 | 587 | 19 | 19 | 19,673 | 4:00 PM | 96 |
| Cypress Hills (![J](/src/mta_od_data/bullets/J.svg)) | Manhattan | 971 | 2,381 | 594 | 377 | 19 | 19 | 20,111 | 7:00 AM | 127 |
| Bay Pkwy (![F](/src/mta_od_data/bullets/F.svg)) | Manhattan | 957 | 1,395 | 769 | 188 | 0 | 0 | 13,091 | 7:00 AM | 152 |
| Bay Pkwy (![F](/src/mta_od_data/bullets/F.svg)) | Southbound | 916 | 1,338 | 162 | 754 | 0 | 0 | 11,168 | 5:00 PM | 109 |
| Aqueduct-N Conduit Av (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 889 | 1,536 | 806 | 83 | 155 | 155 | 13,881 | 7:00 AM | 129 |
| Aqueduct-N Conduit Av (![A](/src/mta_od_data/bullets/A.svg)) | Rockaways | 864 | 1,503 | 82 | 782 | 155 | 155 | 11,627 | 5:00 PM | 127 |
| Beach 90 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Rockaway Park | 750 | 1,789 | 16 | 735 | 0 | 0 | 1,088 | 5:00 PM | 87 |
| Rockaway Park-Beach 116 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Inbound | 646 | 1,050 | 646 | 0 | 0 | 0 | 0 | 7:00 AM | 64 |
| Beach 90 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Inbound | 635 | 1,517 | 612 | 23 | 0 | 0 | 1,213 | 7:00 AM | 89 |
| Beach 36 St (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 600 | 1,671 | 555 | 45 | 0 | 0 | 5,288 | 7:00 AM | 99 |
| Beach 44 St (![A](/src/mta_od_data/bullets/A.svg)) | Manhattan | 567 | 1,216 | 490 | 77 | 0 | 0 | 5,767 | 7:00 AM | 80 |
| Beach 36 St (![A](/src/mta_od_data/bullets/A.svg)) | Far Rockaway | 532 | 1,458 | 30 | 502 | 0 | 0 | 4,481 | 5:00 PM | 66 |
| Rockaway Park-Beach 116 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Last Stop | 529 | 859 | 0 | 529 | 0 | 0 | 0 | 6:00 PM | 49 |
| Beach 44 St (![A](/src/mta_od_data/bullets/A.svg)) | Far Rockaway | 496 | 1,063 | 63 | 433 | 0 | 0 | 4,921 | 6:00 PM | 53 |
| Beach 98 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Inbound | 373 | 793 | 360 | 14 | 0 | 0 | 876 | 7:00 AM | 45 |
| Beach 98 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Rockaway Park | 353 | 746 | 8 | 345 | 0 | 0 | 759 | 6:00 PM | 36 |
| Beach 105 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Inbound | 253 | 386 | 248 | 5 | 0 | 0 | 641 | 7:00 AM | 36 |
| Beach 105 St (![A](/src/mta_od_data/bullets/A.svg) ![S](/src/mta_od_data/bullets/S.svg)) | Rockaway Park | 238 | 361 | 0 | 238 | 0 | 0 | 529 | 5:00 PM | 25 |

</details>

## Charts

### Riders On and Off by Station Direction

<details open>
<summary>Chart</summary>

![Riders On and Off by Station Direction](by_station_direction-riders.svg)

</details>
