# H+1 BTC: retrieve the next move that followed a similar hourly word

Exploratory analog forecasting. Encode the last completed hour as a 12-symbol word (up/flat/down signs of consecutive five-minute moves), match by Hamming distance against 34 earlier hourly words in the preceding 36 hours, and average the known direction after all tied nearest words. Exclude the immediately preceding motif as its response would overlap the current matching word; every retrieved response ends before the current word. Use that vote and its interaction with the locked CUT decision margin, plus normalized current-hour return. The matched control applies a single fixed seed-81531 permutation only to the current word, preserving the symbol multiset and all eligible histories. A one-feature net-only update provides another control.

Frozen Bitstamp 2018 warm-up for January features, 8,760 TRAIN origins in 2019, 17,520 MONITOR origins in 2020–21. Fit standardization and logit-offset coefficients on TRAIN only with fixed L2 0.05. 1,000 paired daily block bootstrap draws, seed 172050; unchanged H+1 target, no abstention and no reserve access.

| Arm | Balanced accuracy | Paired interval versus CUT (percentage points) | Repairs / harms |
|---|---:|---:|---:|
| CUT | 55.308% | — | — |
| Current hour net only | 54.557% | [−1.050, −0.470] | 272 / 405 |
| Nearest proper chronological motif | 54.481% | [−1.127, −0.543] | 295 / 441 |
| Permuted current word | 54.668% | [−0.953, −0.323] | 296 / 409 |

No evidence the chronological word identifies better analogs: it lost to CUT and to the fixed permutation. Some corrective cases coexist with many more added errors. No variant is promoted. This comparison does not rule out different anchors or exogenous context, but does not support tuning this same short history on the exposed monitor.

Reproduce with `OPENBLAS_NUM_THREADS=1 python run.py <frozen-input-parent> <frozen-hourly-bank.npz>`; bank SHA-256 checked before read, no raw rows or predictions distributed.
