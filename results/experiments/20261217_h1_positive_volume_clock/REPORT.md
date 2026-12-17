# BTC H+1: last ten positive-volume minute bars

Retest one empirical consequence of the zero-volume source audit. In the last closed Bitstamp hour take the signed net move over its last ten positive-volume minutes, normalized by that hour's total absolute return. Compare fixed last ten wall-clock minutes, a fictitious 20-minute circular shift of the activity mask, and an age-only control. The full rules include the same span of the true ten-print lookback in a CUT-score interaction. A sparse hour with fewer than ten positive-volume bars falls back to fixed minutes. Each zero-volume row in this exact sample has unchanged close; the test does not distinguish an outage from genuine inactivity and does not infer a per-trade sequence.

8,760 TRAIN origins from 2019, 17,520 2020/21 monitor origins; same CUT target and bank checks. Source files through 2021 only, no test reserve access. Fixed 0.05 ridge and TRAIN-only normalization for logit correction; paired day-block bootstrap (1,000 draws, seed 172050). Mask shift preserves activity count, not the information encoded by its real timing.

| Rule | Balanced accuracy | Paired delta (pp) | Repairs/harms |
|---|---:|---:|---:|
| Original CUT | 55.308% | 0 | 0/0 |
| Age only | 55.301% | −0.007 | 3/4 |
| Wall clock | 55.109% | −0.199 | 223/258 |
| Positive-volume clock | 55.092% | −0.216 | 248/286 |
| Rotated mask | 55.012% | −0.296 | 207/259 |

True print timing lengthens the window on 1,459 monitor origins and changes the feature on 1,437. Six sparse hours use the fallback. The active clock is worse than wall time and below CUT in both years (pooled paired interval −0.486 to +0.034 pp). Do not retain. Historical zero-volume drift is still a valid data-quality concern, not a directional signal.
