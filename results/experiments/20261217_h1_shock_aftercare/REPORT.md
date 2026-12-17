# BTC H+1 — immediate response to an intrahour shock

Exploratory paired test; reject this feature group for now. Balanced accuracy on the same 17,520 Bitstamp 2020–21 monitoring hours:

| Rule | Balanced accuracy |
| --- | ---: |
| Frozen CUT | 55.308% |
| Shock only | 54.790% |
| Shock + next 5-minute response | 54.811% |
| Shock + fixed last block | 54.889% |
| Shock + rotated response | 54.860% |

The aligned variant repaired 201 errors and introduced 289 errors (490 decisions changed). Its paired calendar-day bootstrap interval versus CUT is −0.746 to −0.263 percentage points, negative in both calendar years. Its +0.022-point difference from shock alone is not evidence that local order helps: fixed and rotated controls both scored higher.

## Fixed recipe
Use the last 60 fully closed one-minute moves at the forecast origin, equally divided into twelve five-minute moves. Select the first maximum absolute move among the first eleven blocks (so the next block exists). Normalize by the sum of absolute moves, then encode the selected signed move, its position, and both the signed subsequent move and its sign interaction with the shock. The fixed control uses the final block; the rotated control takes block (shock index + 5) modulo 12. It is not necessarily a pure rotation-independent null, since both it and the main feature are constructed from the same hour. All are available before the same next-hour label. Hold the CUT log-odds margin fixed as an offset; standardize and fit a logistic ridge coefficient (penalty 0.05, no added intercept) using only 8,760 TRAIN hours in 2019. Bootstrap 1,000 whole calendar days, seed 172050. This is not a new token alphabet or an investment simulation.

`python run.py INPUT_ROOT FROZEN_H1_BANK.npz` uses NumPy, pandas, SciPy and scikit-learn. INPUT_ROOT points to the audited Bitstamp yearly minute files under its input subdirectory (2018–21 only). The script checks the exact H1 prediction-bank SHA-256, monotone timestamps and the pre-2022 cutoff. Only code and aggregates are published. The 2022–26 reserve was not read.
