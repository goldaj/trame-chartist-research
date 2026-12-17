# H+1 BTC: does recent forecast bias recur in the same UTC quarter-day?

Exploratory test on frozen CUT probabilities. Compare adding (a) a global online average of observed residuals, (b) the global average plus the same six-hour UTC bin's recent residual bias relative to the global component, and (c) the global average plus the opposite UTC quarter's recent bias, a matched two-feature control. All averages have a fixed 14-day exponential time scale and no fitting of this scale. The phase is the UTC bin of the target close time, known before forecasting. A target close t_older is usable only if strictly earlier than the current decision boundary t−3600, not merely earlier than the current target close. The truth is read only after becoming eligible. That one-hour embargo is deliberately conservative; the boundary equality convention is not tuned.

8760 pre-2020 TRAIN origins; exact 17,520 hourly 2020–21 historical MONITOR origins. Fixed L2 0.05 logistic offset update, with offset and scaling coefficients trained only on TRAIN. The state changes on MONITOR only after observed labels become eligible. Paired day-block bootstrap, 1,000 draws seed 172050. No 2022–2026 data or market actions.

| Arm | Balanced accuracy | Paired interval versus CUT (percentage points) | Repairs / harms |
|---|---:|---:|---:|
| CUT | 55.308% | — | — |
| Global prequential feedback | 55.400% | [−0.199, +0.372] | 325 / 308 |
| Same UTC quarter feedback | 55.076% | [−0.553, +0.086] | 412 / 452 |
| Opposite UTC quarter feedback | 55.221% | [−0.357, +0.186] | 324 / 338 |

The same-quarter hypothesis lost to both the simpler global feedback and the opposite-quarter control. Global feedback made positive but small changes in both years (+0.037 and +0.133 points); its pooled interval includes zero and it is not promoted. This distinguishes post-close causal recomputation from evidence of an improvement.

Reproduce with `OPENBLAS_NUM_THREADS=1 python run.py <unused-frozen-root> <frozen-hourly-bank.npz>`; score-bank digest checked before use, no raw prices loaded or distributed.
