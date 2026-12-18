# EIA weekly petroleum inventory: archived releases are not always Wednesday

2026-12-18, TRAME macro source qualification; no forecast. EIA's [weekly report explanation from April 2020](https://www.eia.gov/TODAYINENERGY/detail.php?id=43375) describes the normal Wednesday 10:30 ET publication of petroleum supply/stock balances. The [historical release index](https://www.eia.gov/petroleum/supply/weekly/archive/) explicitly separates the Friday ending date from the release date and links dated issue files. Use the date on the issue, not the ending week or today's holiday table.

On all **105 releases dated 2020 or 2021** in the index, 92 were on the nominal Friday +5-day schedule (Wednesday), 11 were one day later (Thursday), and 2 were two days later (Friday). Thus a naive join based on the normal weekday would introduce 13/105 reports early: 7/53 in 2020 and 6/52 in 2021. These are counts of issue dates, not market observations or exact arrival timestamps. The 2020 archive count includes the report dated Jan 3 for the final reporting week of 2019.

## Date exceptions reproducible from the indexed pairs

| Week ended | Archived issue date | Civil days after Friday |
|---|---|---:|
| 2019-12-27 | 2020-01-03 | 7 |
| 2020-01-17 | 2020-01-23 | 6 |
| 2020-02-14 | 2020-02-20 | 6 |
| 2020-05-22 | 2020-05-28 | 6 |
| 2020-09-04 | 2020-09-10 | 6 |
| 2020-10-09 | 2020-10-15 | 6 |
| 2020-11-06 | 2020-11-12 | 6 |
| 2021-01-15 | 2021-01-22 | 7 |
| 2021-02-12 | 2021-02-18 | 6 |
| 2021-05-28 | 2021-06-03 | 6 |
| 2021-07-02 | 2021-07-08 | 6 |
| 2021-09-03 | 2021-09-09 | 6 |
| 2021-10-08 | 2021-10-14 | 6 |

Reproduction: carry the release month over blank header cells, parse data end cells with an explicit month when present (otherwise same month), and assign the prior year for a December end in a January issue. Compute UTC-midnight differences on the calendar dates only, then check all origin dates in the Friday column are Fridays. Do not read 2022 and later values into the experiment. A specific delayed issue is [January 22, 2021](https://www.eia.gov/petroleum/supply/weekly/archive/2021/2021_01_22/wpsr_2021_01_22.php).

## Decision for TRAME

The index allows a historical *date* gate for all 105 issue files, not a guarantee of within-day receipt. To avoid a false intraday clock, a conservative replay can use the next UTC midnight only after validating the dated issue and row provenance, and only if treating a dated ET issue as available before that midnight is separately substantiated. A strictly date-only treatment can wait until the entire ET release day ends (04:00 or 05:00 UTC next date); this is a conservative convention, not proof of first receipt. Retain the previous known issue on unqualified dates. The EIA's [regular schedule](https://www.eia.gov/petroleum/supply/weekly/schedule.php) is not evidence that every historic delayed report used today's alternate hour. The inventory stock number cannot by itself be called a market surprise: historical consensus would require its own earlier release timestamp.

Potential feature, once qualified: one release-to-release crude inventory change and an age indicator; compare an unchanged observation after an extra day, matched origins and a fixed reserve. No price data, fit, score or reserve access in this audit.
