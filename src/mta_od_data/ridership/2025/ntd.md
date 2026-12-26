# Ridership Compared With the National Transit Database

How our routed riders compare with what the MTA reports to the National Transit Database (NTD), from 2025-01-01 to 2025-12-31. We count 0.2% fewer unlinked trips than it does. [How to read this](#how-to-read-this).

## All of 2025

<details open>
<summary>Table</summary>

| Measure | Ours | NTD | Difference |
| --- | ---: | ---: | ---: |
| Unlinked Trips | 2,310,866,823 | 2,315,209,369 | −0.2% |
| Passenger-Miles | 8,029,981,972 | 8,111,715,207 | −1.0% |
| Train-Miles | 42,158,327 | 39,245,139 | +7.4% |

</details>

## Unlinked Trips by Month

<details open>
<summary>Table</summary>

| Month | Ours | NTD | Difference |
| --- | ---: | ---: | ---: |
| January 2025 | 177,792,375 | 178,831,194 | −0.6% |
| February 2025 | 169,591,235 | 169,430,889 | +0.1% |
| March 2025 | 195,199,042 | 194,298,269 | +0.5% |
| April 2025 | 198,457,718 | 197,133,664 | +0.7% |
| May 2025 | 205,320,821 | 204,151,128 | +0.6% |
| June 2025 | 192,780,789 | 192,235,896 | +0.3% |
| July 2025 | 181,499,366 | 184,399,096 | −1.6% |
| August 2025 | 181,054,642 | 186,859,140 | −3.1% |
| September 2025 | 203,434,875 | 202,495,480 | +0.5% |
| October 2025 | 210,793,221 | 211,953,701 | −0.5% |
| November 2025 | 193,008,756 | 192,922,925 | +0.0% |
| December 2025 | 201,933,983 | 200,497,987 | +0.7% |

</details>

## Average Day

### Unlinked Trips

<details open>
<summary>Table</summary>

| Day | Ours | NTD | Difference |
| --- | ---: | ---: | ---: |
| All Days | 6,331,142 | 6,343,039 | −0.2% |
| Weekday | 7,158,102 | 7,289,288 | −1.8% |
| Saturday | 4,812,153 | 4,745,101 | +1.4% |
| Sunday | 3,699,430 | 3,640,261 | +1.6% |

</details>

### Passenger-Miles

<details open>
<summary>Table</summary>

| Day | Ours | NTD | Difference |
| --- | ---: | ---: | ---: |
| All Days | 21,999,951 | 22,223,877 | −1.0% |
| Weekday | 24,955,084 | 25,713,866 | −3.0% |
| Saturday | 16,366,852 | 16,132,129 | +1.5% |
| Sunday | 12,800,554 | 12,443,127 | +2.9% |

</details>

### Train-Miles

<details open>
<summary>Table</summary>

| Day | Ours | NTD | Difference |
| --- | ---: | ---: | ---: |
| All Days | 115,502 | 107,521 | +7.4% |
| Weekday | 127,834 | 121,863 | +4.9% |
| Saturday | 88,291 | 77,364 | +14.1% |
| Sunday | 80,818 | 72,183 | +12.0% |

</details>

## How to Read This

- **Unlinked trips** are rides on one train each, so a journey with a transfer has two.
- **Passenger-miles** are how far all the riders ride, and **train-miles** how far all the trains run.
- Train-miles come only from the timetable, not from any riders, so they check our GTFS and track lengths, not our routing.
- Ours include fare evaders, and leave out the Staten Island Railway, which the NTD counts separately.
- Our trains run the regular timetable, without planned work or canceled trains.
- The NTD's average weekday leaves out holidays. Ours doesn't.
- The two aren't fully independent. The NTD's numbers, the OD data, and the fare evasion rates all come from the MTA, so they can share its mistakes.

The NTD's numbers, and where they're from, are in `ntd.json5`.

Produced by `mta-od-data ntd --full-year --markdown-out src/mta_od_data/ridership/2025/ntd.md`
