# J+1 BTC: occupation of positive and negative intraday barriers

Exploratory; no selection on the 2022–2026 reserve. The signed occupancy change is the proportion of completed half-hour prices above a positive barrier minus below its negative counterpart, late minus early in the completed day. A barrier is measured at 0.5, 1, or 1.5 times the square root of the sum of squared half-hour returns. The test compares these three features plus the scaled daily net move against the net move alone and against the same three features after a fixed shuffling of within-day moves; TWIN is unchanged. The final feature point is one minute before the decision boundary. Labels are BTC direction next day, unchanged across arms.

Fixed 2019 TRAIN (365), 2020–21 MONITOR (731), Bitstamp. Frozen chronological windows, no tuning across candidates. Fit TRAIN-only standardization and logit-offset updates with L2 coefficient 0.05; fixed shuffle seed 81531 and 1,000 weekly paired bootstrap draws, seed 172039. Python/NumPy/pandas/SciPy/scikit-learn, single BLAS thread. Reproduce with `OPENBLAS_NUM_THREADS=1 python run.py <frozen-input-parent> <frozen-daily-bank.npz>`; expected bank content digest is asserted in code. The underlying data and score bank are not published here.

| Arm | Balanced accuracy | Paired interval vs TWIN (percentage points) | Repairs / harms |
|---|---:|---:|---:|
| TWIN | 56.317% | — | — |
| Scaled daily net only | 57.267% | [−0.953, +2.879] | 30 / 24 |
| Ordered barrier occupation | 54.558% | [−4.479, +1.061] | 39 / 53 |
| Permuted barrier occupation | 56.541% | [−2.821, +3.286] | 60 / 59 |

The ordered variant underperforms the reference, the matched shuffle and the simpler net move. The net-only gain is not confirmed: its sign reverses from +2.344 points in 2020 to −0.267 in 2021. No branch is promoted.
