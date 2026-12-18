# J+1 BTC: acceptance beyond the previous completed day's range

Hypothesis: orderly acceptance above or below the preceding daily range could convey more than the most recent return. Use half-hour closes from two completed UTC days; define previous day's range, then measure signed fraction of the latest day spent outside it, its late-minus-early change, and the interaction with TWIN margin. Compare with net return alone. Original reversal control was a diagnostic mistake: it simply negates the late-minus-early regressor and its interaction, while leaving every other regressor identical, so an unconstrained refitted decoder returns the same scores. Preserve that sanity result explicitly, then add a single fixed seed-81531 permutation of the latest day's half-hour closes as the after-the-fact negative-control repair (not for choosing a model).

365 TRAIN dates in 2019, 731 fixed 2020–21 historical MONITOR dates, same TWIN origins and target. Last included half-hour sample is one minute before the decision boundary. Train scaling and L2 0.05 offset coefficients on TRAIN only; 1,000 weekly paired draws seed 172039, reserve closed.

| Arm | Balanced accuracy | Paired interval versus TWIN (percentage points) | Repairs / harms |
|---|---:|---:|---:|
| TWIN | 56.317% | — | — |
| Net move, scaled to prior range | 57.190% | [−1.249, +2.935] | 31 / 26 |
| Ordered prior-range acceptance | 53.795% | [−5.491, +0.346] | 49 / 64 |
| Reversal (same feature space) | 53.795% | [−5.491, +0.346] | 49 / 64 |
| Fixed permutation (control repair after first pass) | 51.512% | [−8.354, −1.168] | 63 / 95 |

Ordered acceptance did better than arbitrary permutation but fell below TWIN in both years. The simpler net-only variant does not replicate in 2021: +2.429 points in 2020 converts to −0.521 in 2021. No candidate retained; the reversal is not independent negative-control evidence.

Reproduce with OPENBLAS_NUM_THREADS=1 python run.py <frozen-input-parent> <frozen-daily-bank.npz>. Frozen bank digest checked in code. No raw prices or prediction bank distributed.
