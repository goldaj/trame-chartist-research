# BTC H+1: the order of semivariance does not improve the gate

Splitting the previous 24 completed hourly returns into older and newer halves did not improve next-hour direction. The gate chooses between the same frozen CUT and min15 calls, only on disagreements. On 17,517 matched pre-2022 monitor hours:

| Gate | Balanced accuracy | Repairs / harms vs CUT |
|---|---:|---:|
| Unchanged CUT | 55.306% | 0 / 0 |
| Prediction margins only | 55.224% | 160 / 167 |
| Unordered variation | 55.024% | 185 / 225 |
| Ordered variation | 55.036% | 184 / 222 |

Order adds +0.012 percentage points relative to the unordered control (week bootstrap 95% interval −0.062 to +0.085 points). Against unchanged CUT it loses 0.270 points (−0.467 to −0.074) and loses in each year. Neither new gate is retained. The result is exploratory; no J+1 claim or reserve evaluation.

## Clock and reproduction

The frozen predictor export stores the **target close** at t; the Bitstamp CSV stores the **bar open**. The first implementation treated both as bar opens; the direction-alignment assertion failed before fitting, and no score was produced by that implementation. The original exporter `research/s3r_exotic/censor.py` documents the convention explicitly: target label t = last observed bar open + 2h. The corrected parser uses t−2h as the last observed bar open and t−1h as the target bar open. It asserts every eligible nonflat direction against the independently read input closes. Only pre-2022 records are processed. TRAIN: 26,234 origins from 2017–2019 (8,403 disagreements); MONITOR: 8,757 in 2020 and 8,760 in 2021 (5,197 disagreements). Forecasts scored on common origins, with no abstention, no orders and no PnL.

[Preregistration](PREREG.md) · [Code](pilot.py) · [Metrics](metrics.json). Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python pilot.py <TRAME scratch root>` using the pinned export and historical archive; raw rows and model weights are not republished here.
