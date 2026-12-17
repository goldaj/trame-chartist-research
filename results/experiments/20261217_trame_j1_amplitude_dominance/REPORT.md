# Relative intraday amplitude dominance at J+1

Same origins for every comparison: 1,093 TRAIN origins and 364 exploratory 2021 MONITOR origins. Input digests verified; the frozen protocol was published before replay.

| Rule | Balanced accuracy (%) | Repairs / harms vs TWIN | H1 / H2 delta (pp) |
|---|---:|---:|---:|
| TWIN | 55.838 | 0 / 0 | 0 / 0 |
| Pair rank contrast | 56.548 | 32 / 29 | +3.297 / −1.914 |
| No last field | 56.207 | 27 / 25 | +2.723 / −1.998 |
| One-day lag | 54.594 | 10 / 14 | −1.697 / −0.778 |
| Median contrast | 54.108 | 36 / 41 | −3.419 / +0.024 |

The weighted-across-classes pooled primary delta is +0.710 pp against TWIN, but only +0.341 pp over the no-field token. The calendar-block 95% interval versus TWIN is [−2.926,+3.866] pp. Both the negative second half and nonpositive lower bound fail the prespecified retention rule. This is not a new validated directional signal. Do not select or tune this family on the reused monitor. No reserve or trading.
