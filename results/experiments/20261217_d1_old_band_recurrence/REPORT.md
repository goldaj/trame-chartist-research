# BTC J+1: recrossings of the previous price band

Freeze the 25th and 75th percentiles of five-minute close samples from the day preceding the last closed Bitstamp day. On the last day count side changes at each old line and use lower minus upper crossing frequency. Compare occupancy imbalance alone (fraction above old upper minus fraction below old lower), the additional real crossing signal, and the same close observations with only interior order permuted. Keep first/last positions fixed and the exact same occupancy in the witness. Hypothesis: chopping through an old boundary is different from dwelling beyond it. This is a fixed exploratory test, not a contemporaneous signal during that day.

Same 2019 TRAIN (365), exact 2020/21 MONITOR (731) and frozen TWIN score-minus-prior. Both windows end by the TWIN issue origin t−86400; no raw year beyond 2021 or reserve data was read. TRAIN-only scaling, fixed ridge 0.05, weekly paired bootstrap with 1,000 draws and seed 172055; all models change only the score offset.

| Rule | Balanced accuracy | Paired delta (pp) | Repairs/harms |
|---|---:|---:|---:|
| Original TWIN | 56.317% | 0 | 0/0 |
| Occupancy only | 52.738% | −3.579 | 36/68 |
| Real recurrence | 50.513% | −5.803 | 45/91 |
| Permuted recurrence | 52.364% | −3.953 | 46/80 |

The actual order loses to every control and is below TWIN in both years (pooled paired interval −8.471 to −3.137 pp). Shuffling does not repair the baseline discrepancy; old-band occupancy itself hurt. No retained model or independent 60% confirmation.
