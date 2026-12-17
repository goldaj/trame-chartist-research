# Early Binance perpetual open-interest archives: duplicates and provenance

**Source audit, not a directional backtest.** On 2026-12-17, retrieved four official daily BTCUSDT futures metrics zips and matched each current distributor checksum. Tried the adjacent 2020-08-31 object separately (HTTP 404; this alone does not establish historical first listing). The archive is public; no trading account or credentials were used.

| UTC object date | CSV rows | Unique timestamps | Duplicate groups | Conflicting duplicates | Missing exact five-minute slots |
|---|---:|---:|---:|---:|---:|
| [2020-09-01](https://data.binance.vision/data/futures/um/daily/metrics/BTCUSDT/BTCUSDT-metrics-2020-09-01.zip) | 576 | 288 | 288 | 0 | 0 |
| [2020-09-02](https://data.binance.vision/data/futures/um/daily/metrics/BTCUSDT/BTCUSDT-metrics-2020-09-02.zip) | 576 | 288 | 288 | 0 | 0 |
| [2021-01-01](https://data.binance.vision/data/futures/um/daily/metrics/BTCUSDT/BTCUSDT-metrics-2021-01-01.zip) | 576 | 288 | 288 | 0 | 0 |
| [2021-05-19](https://data.binance.vision/data/futures/um/daily/metrics/BTCUSDT/BTCUSDT-metrics-2021-05-19.zip) | 570 | 285 | 285 | 0 | 3 |

All duplicates in the samples were identical raw CSV lines; they are not ten-minute or two-and-a-half-minute observations. 19 May is missing 11:30, 11:35 and 12:45 UTC, despite first/last rows looking complete. Each ZIP response carried an HTTP Last-Modified date of 2026-03-18; this describes the served object, not when historical values were first published. The [archive's replacement policy](https://github.com/binance/binance-public-data#updates) and [open provenance question](https://github.com/binance/binance-public-data/issues/509) do not establish contemporaneous availability. The latter is a community question, not a provider attestation of the old timestamp or quantity semantics.

Checking procedure: verify SHA-256 against the sibling .CHECKSUM object, open the CSV, group rows by exact create_time, count unique raw lines within each group, and subtract observed times from the expected UTC grid. Original compressed digests:

```
9a9c0518bfb939032afe97a6b1708668ec833457743b1ba6ef448fb157722ae3  2020-09-01
d696c01e35bb901b660c6144bde8dc4627b5aa6c717786ad3da212c8add348a1  2020-09-02
9c42e4fa6048b185439a3d744066fa1d2bf0637b3654da53bb8930d1a3da364a  2021-01-01
a52248674b4789b3cfb94a1138d48dbaf8b6ad27259c42db5c6a2d0de5f86b58  2021-05-19
```

A future retrospective pilot must deduplicate identical observations and quarantine conflicting timestamps, preserve missingness, and separate changes in native quantity from notional value (which can import price into the candidate signal). Do not use archive rows as proof of availability at create_time. Require an effective-dated clock/source document or separate the results as retrospective timing sensitivities, with an explicit conservative delay. No reserve data were opened.

## Dated provider evidence

- The [Binance derivatives changelog](https://developers.binance.com/en/docs/products/derivatives-trading-options/change-log) dates the launch of the USD-M *current* open-interest snapshot endpoint to 2019-12-19, and the addition of a timestamp field to that endpoint to 2020-05-14. Its 2020-07-22 notice for historical open interest is under **COIN-M**, not evidence for the USD-M metrics ZIP series.
- Binance's [2020-06-01 historical-data announcement](https://www.binance.com/en/support/announcement/detail/360044357931) describes historical trades, not open-interest snapshots or these daily metrics files.
- Binance's [2021-12-08 USD-M connector documentation revision](https://github.com/binance/binance-futures-connector-python/wiki/USDT-M-Futures/c2d8b5dae6d815c44c6cad46400a74b981480d38) explicitly attests the historical open-interest endpoint and listed a five-minute period plus a rolling 30-day window. That establishes documentation by this date; it neither proves the launch date nor equates historical API observations with the re-issued archive data. The distinction between observation timestamp and public reception remains unresolved for the early ZIPs.

A future availability-qualified test could use a genuinely contemporaneous capture of the USD-M historical/statistics API and check exact field-level agreement with the archived dates, before deciding whether to reuse the archive. A new approved data source or a separately labelled retrospective test is preferable to silently assuming instantaneous availability.

## Native quantity versus notional: a fixed monthly-start sample

Used only the first UTC day of each month from September 2020 through December 2021, all 16 current ZIPs checksum-matched. Deduplicated raw identical lines. For consecutive rows exactly five minutes apart within a day, compared the sign of the decimal difference in the two published fields `sum_open_interest` and `sum_open_interest_value`, counting zero as its own sign. **1,075 / 4,590 (23.42%)** disagree. This compares two representations of positioning, not forecasts or market returns.

In chronological order, the disagreement counts are
`56,37,70,79,57,62,72,66,59,73,79,61,75,66,81,82`. Every day has 287 exact adjacent pairs except 2021-10-01, which has 285 (one non-five-minute transition discarded after deduplication). This result does not identify the price used in notional conversion or establish publication timing. It shows why the two fields must be tested separately, with quantity as the primary non-price feature and notional as a comparator, never silently substituted.
