# The Tokyo/New York yen contrast hurts BTC J+1

Matching both complete FX sessions leaves **207 of 731** monitor origins
(144 in 2020, 63 in 2021), with 463 earlier training days. On these dates
the existing TWIN baseline scores **60.351%**. The signed average reduces
it to **54.321%** (17 repairs, 30 harms) and the New York-minus-Tokyo
contrast to **50.956%** (18 repairs, 38 harms; paired 95% interval
[−15.232, −3.074] points). The unsigned average is also worse at **56.411%**.
All variants are worse in both monitor years. Keeping plain TWIN on
inactive days, the full-panel comparison is 56.317% baseline versus
54.635%, 53.682%, and 55.189%, respectively. No FX variant is retained.

**Post-hoc coverage diagnostic.** Unchanged TWIN scores 54.740% on the 524
other days. From 4,096 random selections matched on year/month/UTC weekday
and exact support per stratum, only 3.83% match or beat 60.351% (median
56.883%). This is a descriptive finding about where TWIN performs well,
not a new forecast improvement or a confirmed 60% full-panel result.
There have been repeated looks at this monitor, and archive completeness
is not authenticated historical availability. A clean replication with a
live or timestamped availability proxy is needed before treating
completeness as a confidence signal. Do not select or refit on the monitor.

Use the local hashed FX extract from the [hourly protocol](../20261217_trame_fx_yen_hourly/REPORT.md)
and the locked daily bank. Run `python audit.py FX_EXTRACT.gz DAILY_BANK.npz`.
The late diagnostic learns no coefficients and does not change any decision.
The 2022–2026 reserve was not opened.
