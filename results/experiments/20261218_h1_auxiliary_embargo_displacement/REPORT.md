# H+1 BTC: equal-width auxiliary shape with different information cutoffs

Exploratory robustness check of a fixed four-feature price shape: net move relative to absolute movement, mean signed displacement from the start/end chord, last-quarter acceleration relative to the preceding three quarters, and its interaction with the locked CUT margin. Use exactly 60 one-minute returns for every arm: shift the entire auxiliary window so the last reading is 1, 5 or 15 minutes before forecast time. This does not amputate different lengths. CUT's information clock and baseline probabilities stay frozen; this is not a full trading-latency simulation.

Fit only the 8,760 TRAIN rows of 2019, monitor exact 17,520 UTC hourly origins in 2020–21 with identical target, fixed L2 offset 0.05, TRAIN-only feature scaling and 1,000 paired daily blocks (seed 172050). Input Bitstamp minute files through 2021 and pinned SHA-256 bank, no reserve use.

| Arm | Balanced accuracy | Paired interval versus CUT (percentage points) | Repairs / harms |
|---|---:|---:|---:|
| CUT | 55.308% | — | — |
| Auxiliary ends −1 minute | 54.891% | [−0.721, −0.147] | 319 / 391 |
| Auxiliary ends −5 minutes | 54.633% | [−0.987, −0.377] | 353 / 470 |
| Auxiliary ends −15 minutes | 54.884% | [−0.711, −0.116] | 325 / 401 |

The 1- and 15-minute configurations perform essentially alike; the 5-minute one declines further. All lose to CUT in both years, and all paired intervals are wholly negative. No evidence that this shape's last few known minutes improve the reference. No promotion and no general inference about other grammars or production latency.

Reproduce with OPENBLAS_NUM_THREADS=1 python run.py <frozen-input-parent> <frozen-hourly-bank.npz>. No raw rows distributed.
