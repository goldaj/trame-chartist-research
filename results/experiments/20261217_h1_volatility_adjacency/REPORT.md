# H+1: does minute-volatility clustering help CUT?

On the last fully closed Bitstamp hour, add lag-one adjacency of absolute minute returns to a magnitude-only token (share of absolute variation in the five largest minutes). A fixed within-hour permutation preserves the magnitudes but breaks chronological neighbors. The same logistic residual adjustment, ridge coefficient and train-only scaling apply to each arm. Training: 2019, 8,760 origins; historical monitor: 2020–2021, 17,520 identical origins. The 2022–2026 reserve was not loaded.

| Variant | Balanced accuracy | Corrections / new errors |
|---|---:|---:|
| Locked CUT | 55.308% | 0 / 0 |
| Magnitudes only | 55.172% | 11 / 35 |
| Actual adjacency | 55.302% | 164 / 164 |
| Shuffled adjacency | 55.212% | 29 / 46 |

The actual token is -0.006 percentage points against CUT (paired calendar-day bootstrap 95% interval [-0.212, +0.190] pp). Its difference changes sign across years (+0.283 pp in 2020; -0.292 pp in 2021). No evidence to promote it. The control is one prespecified permutation, not a significance test for real versus shuffled. Reproduction: run.py takes the frozen source directory and the locked H+1 prediction bank; metrics.json contains only aggregates.
