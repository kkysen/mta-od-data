# Ridership by Line

This report counts the ridership of each line, a stretch of track.
Line ridership is everyone on a train over any part of the line's track, including riders just passing through.
A rider's trip counts once for each line, even if it rides it twice.
A line with express tracks also has separate rows for its `local` and `express` tracks.

The figures are averages per weekday, including fare evaders, over 22 weekdays from 2025-09-16 to 2025-09-22.
The MTA's origin-destination (OD) data estimates how many riders travel between each pair of stations, and `mta-od-data raptor assign-range` works out which trains they take.
The Sep 2025 column shows the riders in the OD data for these dates, without scaling.
The 2019 column scales the OD data for these dates to match the station entries counted in 2019.

- Peak Hour: the hour with the most riders joining the line, by the Sep 2025 figures. It is labeled with the time it starts. Riders join a line by getting on a train there, or by already being on board when the train enters the line's track.
- Riders in Peak Hour: the riders who join in that hour.

Produced by `mta-od-data ridership --by line --month 2025-09 --markdown-out src/mta_od_data/ridership/2025-09/by_line.md`.

## Table

<details>
<summary>Table</summary>

| Line | Sep 2025 | 2019 | Peak Hour | Riders in Peak Hour, Sep 2025 |
| --- | ---: | ---: | --- | ---: |
| Lexington Av | 992,086 | 1,324,001 | 5:00 PM | 109,274 |
| 8 Av | 859,767 | 1,156,767 | 5:00 PM | 91,780 |
| Broadway-7 Av | 837,599 | 1,130,841 | 5:00 PM | 97,916 |
| Broadway | 783,080 | 1,022,664 | 5:00 PM | 81,510 |
| 6 Av | 762,311 | 998,277 | 5:00 PM | 85,692 |
| Flushing | 545,591 | 630,443 | 5:00 PM | 53,735 |
| Queens Blvd | 523,532 | 667,241 | 5:00 PM | 56,016 |
| Lexington Av express | 519,505 | 698,692 | 5:00 PM | 51,944 |
| Lexington Av local | 507,989 | 663,927 | 8:00 AM | 48,787 |
| 8 Av local | 458,514 | 593,937 | 5:00 PM | 43,198 |
| Queens Blvd west | 451,887 | 582,025 | 5:00 PM | 44,479 |
| Broadway-7 Av local | 400,425 | 529,882 | 5:00 PM | 38,995 |
| Canarsie | 398,952 | 450,747 | 5:00 PM | 37,836 |
| Broadway local | 394,026 | 516,839 | 5:00 PM | 38,159 |
| Broadway-7 Av express | 383,093 | 528,143 | 5:00 PM | 39,112 |
| 8 Av express | 361,660 | 503,030 | 5:00 PM | 37,773 |
| 6 Av local | 337,606 | 440,323 | 5:00 PM | 35,658 |
| Broadway express | 337,353 | 434,830 | 5:00 PM | 35,802 |
| 53 St | 329,626 | 430,859 | 5:00 PM | 33,620 |
| Eastern Pkwy | 311,641 | 416,636 | 8:00 AM | 35,568 |
| 63 St | 300,651 | 388,345 | 5:00 PM | 31,187 |
| Manhattan Bridge | 300,362 | 383,000 | 5:00 PM | 29,740 |
| Queens Blvd express | 297,558 | 377,521 | 5:00 PM | 29,747 |
| Queens Blvd local | 292,047 | 389,770 | 7:00 AM | 24,641 |
| 4 Av | 289,977 | 353,098 | 8:00 AM | 30,749 |
| Queens Blvd west express | 287,991 | 364,946 | 5:00 PM | 28,711 |
| Flushing local | 270,256 | 301,367 | 5:00 PM | 22,203 |
| Fulton St | 265,744 | 363,448 | 5:00 PM | 25,292 |
| 6 Av express | 260,277 | 349,642 | 5:00 PM | 28,064 |
| Brighton | 240,100 | 320,306 | 8:00 AM | 24,098 |
| Queens Blvd west local | 199,243 | 264,494 | 8:00 AM | 16,368 |
| Jamaica | 196,993 | 264,940 | 8:00 AM | 19,043 |
| Queens Blvd east | 192,700 | 253,110 | 7:00 AM | 17,201 |
| White Plains Rd | 172,465 | 257,377 | 7:00 AM | 19,701 |
| Jerome Av | 168,652 | 239,085 | 7:00 AM | 13,846 |
| Jerome Av local | 168,643 | 239,071 | 7:00 AM | 13,846 |
| Culver | 164,642 | 207,463 | 8:00 AM | 17,033 |
| Eastern Pkwy express | 155,424 | 208,171 | 8:00 AM | 15,749 |
| SAS Phase 1 | 155,382 | 201,636 | 8:00 AM | 16,601 |
| Culver local | 155,037 | 195,878 | 8:00 AM | 16,132 |
| 4 Av express | 151,115 | 182,538 | 8:00 AM | 15,117 |
| Eastern Pkwy local | 149,543 | 199,400 | 8:00 AM | 13,579 |
| Upper Culver | 149,177 | 187,543 | 8:00 AM | 15,446 |
| Upper Culver local | 146,886 | 184,462 | 8:00 AM | 15,446 |
| Fulton St express | 142,472 | 202,608 | 5:00 PM | 14,327 |
| Crosstown | 140,622 | 163,053 | 5:00 PM | 12,923 |
| 4 Av local | 138,265 | 169,632 | 8:00 AM | 11,758 |
| Pelham | 132,255 | 192,126 | 7:00 AM | 14,528 |
| Lenox Av | 131,291 | 193,099 | 8:00 AM | 11,892 |
| White Plains Rd local | 127,282 | 191,347 | 7:00 AM | 11,819 |
| Concourse | 119,339 | 187,797 | 7:00 AM | 10,628 |
| Jamaica local | 118,857 | 159,442 | 8:00 AM | 11,740 |
| Brighton local | 115,629 | 152,710 | 8:00 AM | 10,523 |
| Concourse local | 112,800 | 176,649 | 7:00 AM | 9,001 |
| Astoria | 104,899 | 122,659 | 8:00 AM | 10,818 |
| Fulton St local | 98,471 | 130,621 | 5:00 PM | 7,578 |
| Nostrand Av | 86,753 | 111,669 | 8:00 AM | 8,407 |
| West End | 85,321 | 111,388 | 7:00 AM | 8,614 |
| Pelham local | 84,110 | 120,455 | 7:00 AM | 7,293 |
| Sea Beach | 82,464 | 90,463 | 7:00 AM | 7,879 |
| Brighton express | 70,677 | 98,013 | 8:00 AM | 7,681 |
| Nassau St | 66,510 | 92,453 | 5:00 PM | 6,291 |
| Hillside Av | 60,434 | 84,031 | 7:00 AM | 5,973 |
| Hillside Av local | 58,333 | 80,984 | 5:00 PM | 5,024 |
| 42 St Shuttle | 50,582 | 67,847 | 5:00 PM | 5,793 |
| Myrtle Av | 50,111 | 63,003 | 8:00 AM | 4,526 |
| Flushing express | 45,926 | 51,455 | 5:00 PM | 8,021 |
| Lower Culver | 42,265 | 57,379 | 7:00 AM | 4,515 |
| Lower Culver local | 39,161 | 53,370 | 7:00 AM | 4,220 |
| Pelham express | 36,926 | 55,556 | 7:00 AM | 5,536 |
| Rockaway | 29,331 | 52,320 | 5:00 PM | 2,808 |
| Jamaica express | 28,644 | 39,191 | 8:00 AM | 4,435 |
| Dyre Av | 26,911 | 40,735 | 7:00 AM | 3,101 |
| White Plains Rd express | 22,315 | 33,171 | 7:00 AM | 5,098 |
| Far Rockaway branch | 17,237 | 35,445 | 7:00 AM | 1,689 |
| Lefferts branch | 17,210 | 26,170 | 7:00 AM | 1,832 |
| Concourse express | 15,423 | 25,897 | 8:00 AM | 3,308 |
| Franklin Av Shuttle | 14,292 | 19,033 | 8:00 AM | 1,243 |
| Rockaway Park branch | 3,712 | 7,336 | 5:00 PM | 337 |
| Culver express | 2,653 | 3,556 | 7:00 AM | 1,558 |
| Upper Culver express | 2,653 | 3,556 | 7:00 AM | 1,558 |
| Hillside Av express | 2,322 | 3,345 | 7:00 AM | 982 |
| Jerome Av express | 408 | 602 | 10:00 AM | 146 |

</details>

## Charts

### Riders by Line

<details open>
<summary>Chart</summary>

![Riders by Line](by_line-riders.svg)

</details>
