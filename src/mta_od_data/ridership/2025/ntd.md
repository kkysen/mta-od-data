# Ridership Compared With the National Transit Database

How our routed riders compare with what the MTA reports to the National Transit Database (NTD), from 2025-01-01 to 2025-12-31. We count 0.2% fewer unlinked trips than it does. [How to read this](#how-to-read-this).

## All of 2025

<details open>
<summary>Table</summary>

| Measure | Ours | NTD | Difference |
| --- | ---: | ---: | ---: |
| Unlinked Trips | 2,311,099,500 | 2,315,209,369 | −0.2% |
| Passenger-Miles | 8,037,394,623 | 8,111,715,207 | −0.9% |
| Train-Miles | 42,269,909 | 39,245,139 | +7.7% |

</details>

## Unlinked Trips by Month

<details open>
<summary>Table</summary>

| Month | Ours | NTD | Difference |
| --- | ---: | ---: | ---: |
| January 2025 | 178,042,717 | 178,831,194 | −0.4% |
| February 2025 | 169,582,935 | 169,430,889 | +0.1% |
| March 2025 | 195,189,677 | 194,298,269 | +0.5% |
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
| Weekday | 7,158,755 | 7,289,288 | −1.8% |
| Saturday | 4,812,820 | 4,745,101 | +1.4% |
| Sunday | 3,699,957 | 3,640,261 | +1.6% |

</details>

### Passenger-Miles

<details open>
<summary>Table</summary>

| Day | Ours | NTD | Difference |
| --- | ---: | ---: | ---: |
| Weekday | 24,980,591 | 25,713,866 | −2.9% |
| Saturday | 16,374,734 | 16,132,129 | +1.5% |
| Sunday | 12,807,196 | 12,443,127 | +2.9% |

</details>

### Train-Miles

<details open>
<summary>Table</summary>

| Day | Ours | NTD | Difference |
| --- | ---: | ---: | ---: |
| Weekday | 128,172 | 121,863 | +5.2% |
| Saturday | 88,529 | 77,364 | +14.4% |
| Sunday | 81,026 | 72,183 | +12.3% |

</details>

## How to Read This

- **Unlinked trips** are rides on one train each, so a journey with a transfer has two.
- **Passenger-miles** are how far all the riders ride, and **train-miles** how far all the trains run.
- Ours include fare evaders, and leave out the Staten Island Railway, which the NTD counts separately.
- Our trains run the regular timetable, without planned work or canceled trains.
- The NTD's average weekday leaves out holidays. Ours doesn't.
- The two aren't fully independent. The NTD's numbers, the OD data, and the fare evasion rates all come from the MTA, so they can share its mistakes.

The NTD's numbers, and where they're from, are in `ntd.json5`.

Produced by `mta-od-data ntd --full-year --markdown-out src/mta_od_data/ridership/2025/ntd.md`
