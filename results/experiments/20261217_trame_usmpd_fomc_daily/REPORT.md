# The same FOMC switch at J+1

This follow-on copies the previous [hourly protocol](../20261217_trame_usmpd_fomc_hourly/PROTOCOL.md)
without changing inputs or switching rule. The origin is the first UTC
midnight after the reconstructed window has closed plus five minutes.
The target is the **following UTC day**, not the day on which the announcement
occurred. Same-origin TWIN is the comparator. 2022–2026 BTC reserve is closed.
The provider workbook still represents a retrospective reconstruction;
this tests availability of the raw underlying observations in principle,
not historical workbook distribution.

| Release | 2017–2019 TWIN to switch hits | 2020–2021 TWIN to switch hits | Monitor changes |
|---|---:|---:|---:|
| Statements | 14 to 14 / 24 | 9 to 7 / 15 | 2 repaired, 4 harmed |
| Minutes | 11 to 12 / 24 | 9 to 6 / 16 | 1 repaired, 4 harmed |

Both categories decline on the 731-day monitor. Combined balanced-accuracy
change with TWIN untouched elsewhere is **−0.653 percentage point**. Exact
paired two-sided p=0.688 for statements and 0.375 for minutes. This adds no
validated J+1 signal and does not replicate the small hourly increase at the
longer horizon. Do not select timing or signals based on this panel.

Reproduce with `python audit.py USMPD.xlsx PATH_TO_DAILY_FORECAST_BANK.npz`.
The original workbook and exact forecast-array contents are hash-locked;
no source data rows are released.
