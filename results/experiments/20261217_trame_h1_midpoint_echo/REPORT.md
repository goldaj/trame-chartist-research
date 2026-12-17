# H+1 midpoint echo does not improve direction

[Predeclared test](PROTOCOL.md) · [replay](replay.py). Same Bitstamp origins, 8,758 TRAIN hours in 2020 and 8,759 exploratory 2021 MONITOR hours, pinned historical minutes and CUT inputs verified.

| Rule | Balanced accuracy | Repairs / harms | First / second half delta (pp) |
|---|---:|---:|---:|
| Unchanged CUT | 53.813% | 0 / 0 | 0 / 0 |
| Current mirrored echo | 53.213% | 143 / 196 | −0.316 / −0.880 |
| Chronological half-order correlation | 53.223% | 221 / 270 | −0.659 / −0.521 |
| One-hour lag of mirror field | 53.730% | 156 / 164 | +0.017 / −0.179 |
| No echo field | 53.813% | 0 / 0 | 0 / 0 |

Primary paired change −0.600 pp, 95% UTC-week-block interval [−1.000,−0.190] pp. Both active, current-time encodings are worse than CUT on both halves. Lower damage from lagging the echo does not establish a useful signal. This rejects the preregistered scope, not every representation of temporal symmetry. No reserve data or trading.
