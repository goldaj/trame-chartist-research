# Waiting for four confirmed misses did not reveal a reliable switch

The predeclared rule reverses CUT/TWIN after at least four already-closed misses **only when at least four of seven other forecasts disagree at the current origin**. It passed neither promotion criterion. Results are 2020–2021 only; no reserve was opened.

| BTC horizon | Test rows | Reference | Current streak + vote | Streak alone | Seven-period-old streak + vote |
|---|---:|---:|---:|---:|---:|
| H+1 | 17,520 | 55.308% | 55.286% | 54.676% | 55.267% |
| J+1 | 731 | 56.317% | 56.442% | 56.669% | 56.317% |

Balanced accuracy. H+1 primary had 586 triggers but changed only 26 decisions (11 repairs, 15 harms), pooled −0.022 percentage points, paired weekly-block 90% interval [−0.067,+0.024]. Annual lift +0.035 point in 2020 and −0.078 in 2021. Blind flipping after a streak hurt both years (pooled −0.632 point, interval [−0.835,−0.430]); the past misses do not imply that the next benchmark call should be reversed.

J+1 primary triggered 27 times but agreed with a majority alternative only once, an observed repair in 2021. The +0.126 point is one decision, lower bound 0.000 and no 2020 changes. Blind reversal flipped 27 days (15 repairs, 12 harms), but lost in 2020 and gained in 2021, with pooled 90% interval [−0.768,+1.678] points. The delayed rule did not switch.

Old scores are updated only after the actual close, with a streak reset at the hourly gap. No training or threshold search was used. This rejects the specified switching policy on the two research years, not the possibility of better error-state definitions or stronger alternatives.

[Protocol](PROTOCOL.md) · [Code](replay.py) · [Metrics](metrics.json)
