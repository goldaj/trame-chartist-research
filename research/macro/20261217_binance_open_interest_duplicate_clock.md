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
