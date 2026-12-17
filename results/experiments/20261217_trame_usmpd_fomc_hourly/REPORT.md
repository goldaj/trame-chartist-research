# A tradable-hour timing check for FOMC futures responses

**Conclusion:** no validation of a directional BTC signal. The switch helped
by two net hits in each of two tiny 2020–2021 cohorts, but had the opposite
sign in 2017–2019. It has insufficient coverage to affect the global score
materially. The independent market feed is nevertheless more informative
to examine than another transformation of the same BTC bar.

The [San Francisco Fed USMPD](https://www.frbsf.org/research-and-insights/data-and-indicators/us-monetary-policy-event-study-database/)
reconstructs event-window prices from LSEG history; the workbook used is a
later release, not evidence that these exact workbook values were available
at the time. The [technical paper](https://www.frbsf.org/wp-content/uploads/wp2025-30.pdf)
defines the statement and minutes windows as −10 to +20 minutes. The test only
uses the values from the next completed hourly origin, 15:00 Eastern at the
observed 14:00 releases, with separate EST/EDT conversion and a 5-minute
buffer. The prediction is for 15:00–16:00 Eastern, not for the hour where the
event response was measured. Follow-up press conferences can still overlap
the statement target. Regular statements exclude seven unscheduled rows.
All 39 regular statements and 40 minutes have both selected instruments
and the 10-year real rate; the latter was audited but not tested.

| Release | 2017–2019 CUT to switch hits | 2020–2021 CUT to switch hits | Monitor changes |
|---|---:|---:|---:|
| Statements | 12 to 8 / 24 | 5 to 7 / 15 | 3 repaired, 1 harmed |
| Minutes | 15 to 14 / 24 | 8 to 10 / 16 | 3 repaired, 1 harmed |

Exact paired two-sided p=0.625 in each monitor cohort. Combined descriptive
lift on the entire 17,520-hour monitor is only **+0.023 percentage point**,
without opening the 2022–2026 reserve. Neither this small whole-panel
difference nor the event-only percentages justify deployment. Infer neither
directional benefit nor absence of a possible event effect from this pilot.

Reproduce with `python audit.py USMPD.xlsx PATH_TO_HOURLY_FORECAST_BANK.npz`.
The original workbook and private predictions are byte-locked by the
script; no source rows or prices are mirrored in this result.
