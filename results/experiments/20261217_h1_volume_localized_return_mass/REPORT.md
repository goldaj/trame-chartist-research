# H+1 BTC: is directional return mass localized in high-volume minutes?

**Exploratory; no candidate retained.** Before the decision, identify the 15 highest-volume minutes of the just-completed hour (stable tie ordering), measure the share of upside and downside minute close-to-close return mass inside that subset, and encode their difference, total concentration, and interaction with the locked CUT logit margin. A zero denominator uses a neutral 1/4. The maximum information time is one minute before the H+1 decision boundary; no reserve was read.

Controls use the exact same 15-minute mask rotated by 19 places or select the last quarter by clock. They therefore have the same feature count, data available, and candidate capacity. Fixed BTC Bitstamp 2019 TRAIN (8,760) and 2020–21 historical MONITOR (17,520), same target and paired origins. Fit only TRAIN, with logit offset and L2 coefficient 0.05, 1,000 daily block bootstrap draws seed 172050.

| Arm | Balanced accuracy | Paired interval versus CUT (percentage points) | Repairs / harms |
|---|---:|---:|---:|
| CUT | 55.308% | — | — |
| Highest volume | 54.993% | [−0.578, −0.031] | 232 / 291 |
| Rotated mask | 55.231% | [−0.300, +0.153] | 177 / 190 |
| Final chronological quarter | 55.171% | [−0.463, +0.163] | 379 / 398 |

The aligned volume mask underperforms CUT in both years (−0.248 and −0.378 points), and also underperforms both controls on the pooled period. This is not a statement about tick-level signed flow or other venues; it is about minute close-and-volume localization for this one fixed decoder.

Reproduce with `OPENBLAS_NUM_THREADS=1 python run.py <frozen-input-parent> <frozen-hourly-bank.npz>`. Input-bank SHA-256 checked in run.py. Market rows and score bank are not published here.
