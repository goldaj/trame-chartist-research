# H+1 · Continuous soft scores still reproduce LAST

[Protocol](PROTOCOL.md) · [Code](run.py) · [Metrics](metrics.json). Protocol/code commit `7ff7fca3ad6b8cf61ffd268a9c27727cf2e4a58b` precedes calculation. Verified 16 native Bitstamp source SHA-256, 26,825 fixtures, 364 feature prefixes, 132 parent online checks, 88 frozen logistic prefix checks. 86/86 parent BA reproduced exactly; 12 new evaluations, 98 total. Two byte-identical complete replays 5.545 s / 5.647 s, raw replay output SHA-256 `9dfb4714c8b6cdffa7f14747e9f6649a4f94425ccf41923bea33587ba4a00893`. The published metrics JSON is a reserialization of the replay object. TRAIN 4,215, CAL 4,416, each MONITOR block 1,335; no change to origin support.

| Estimator | Aug–Sep 2019 BA | Nov–Dec 2019 BA | Nov–Dec absolute lower | Nov–Dec paired lower vs LAST (pp) | Nov–Dec repairs/damages |
|---|---:|---:|---:|---:|---:|
| SOFT-MEAN | 54.954% | 57.019% | 54.691% | 0.000 | 0/0 |
| HARD-SAME-MENU | 54.954% | 57.019% | 54.691% | 0.000 | 0/0 |
| SOFT-LOGIT | 54.954% | 57.019% | 54.691% | 0.000 | 0/0 |
| HARD-LOGIT | 54.954% | 57.019% | 54.691% | 0.000 | 0/0 |
| SOFT-LOGIT-SHIFT7 | 44.646% | 42.897% | 40.886% | -18.224 | 570/758 |
| HARD-LOGIT-SHIFT7 | 45.455% | 43.094% | 40.987% | -18.026 | 561/746 |

**More distinct likelihoods, no distinct choices.** Exact continuous signature deduplication retains 32 heads versus 19 hard signatures on TRAIN/CAL. The matched menu has unanimous decisions on 944/1,335 and 927/1,335 MONITOR origins. Soft mean, hard mean, soft CAL logistic and hard CAL logistic all reproduce LAST exactly over all 2,670 origins (zero repairs/damages, including unanimous subsets). Soft-versus-hard lower bounds are exactly zero. Shifted controls materially reverse direction, including 377 repairs and 550 harms within the unanimous recent origins; these are negative controls, not evidence that the learnt direction is a new predictor. Neither real logit betters LAST; both shifted versions deteriorate. 0/12 paired lower bounds positive vs LAST; 0/12 nominal ≥60%, 0/12 absolute lower ≥60%. No variant selected or tuned on MONITOR.

The continuous likelihood profile adds distinguishable magnitudes but not directional decisions for this fixed ensemble. This agrees with the hard disagreement-gate failure on J1, not a proof that probabilities are useless generally. Seek a genuinely distinct causal feature or broader support; do not keep widening this menu without a pre-outcome argument. No reserve opened, no profitability claim.

Replay with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py <2018H1-root> <2018Q3-root> <2018Q4-root> <2019-root>`. Code and aggregate metrics only.
