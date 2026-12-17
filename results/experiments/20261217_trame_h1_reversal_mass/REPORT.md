# H+1 adjacent-reversal mass: no improvement

Same complete Bitstamp origins, 8,758 TRAIN hours in 2020 and 8,759 exploratory MONITOR hours in 2021. All source hashes checked. Paired intervals use the predeclared mixed-week bootstrap stratified by calendar half.

| Rule | Balanced accuracy | Corrected / spoiled decisions | First / second half change (pp) |
|---|---:|---:|---:|
| CUT | 53.813% | 0 / 0 | 0 / 0 |
| Net/breadth token only | 53.813% | 0 / 0 | 0 / 0 |
| Weighted reversal direction | 53.270% | 188 / 235 | −0.471 / −0.615 |
| Unweighted reversal direction | 53.621% | 125 / 142 | −0.202 / −0.182 |
| Previous-hour weighted sign | 53.606% | 69 / 85 | −0.120 / −0.291 |

Primary paired change −0.543 pp, 95% UTC-week-block interval [−0.985, −0.105] pp (1,000 draws), prespecified criterion fails. More changes did not produce more useful changes: size weighting increased the number of repairs but increased harms even further. This rejects the tested token and fixed selector on these episodes, not arbitrary marked reversal encodings. No 2022–2026 data or reserve touched, no live trades. See the [frozen protocol](PROTOCOL.md) and [aggregate-only replay](replay.py).
