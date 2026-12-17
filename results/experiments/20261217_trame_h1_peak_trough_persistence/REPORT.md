# Largest finite peak/trough persistence at H+1

Same complete Bitstamp/CUT origins: 8,758 TRAIN hours in 2020 and 8,759 exploratory 2021 MONITOR hours. [Frozen protocol](PROTOCOL.md) · [replay with three topology fixtures](replay.py).

| Rule | Balanced accuracy | Repairs / harms vs CUT | First / second half delta (pp) |
|---|---:|---:|---:|
| Unchanged CUT | 53.813% | 0 / 0 | 0 / 0 |
| Current finite persistence sign | 53.636% | 84 / 97 | −0.244 / −0.111 |
| No persistence field | 53.813% | 0 / 0 | 0 / 0 |
| Global extremum order | 53.939% | 287 / 284 | +0.192 / +0.062 |
| Previous-hour persistence sign | 53.485% | 133 / 160 | −0.367 / −0.288 |

Primary paired change −0.177 pp, 95% stratified UTC-week-block interval [−0.438,+0.069] pp, so the primary fails. The simpler extremum-order control moved many more forecasts but added only +0.126 pp, with a paired interval [−0.482,+0.724] pp. Positive calendar-half deltas in this secondary control do not compensate for the wide paired interval and repeated monitor use. No validated signal or 60% result. No reserve or trading.
