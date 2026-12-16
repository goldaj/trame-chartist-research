# A first volatility inversion pulse merits a separate test, not promotion

On 1,826 matched BTC J+1 forecasts, the fixed VIX/VIX3M first-crossing rule reached **54.860%** vs **54.521%** for TWIN (+0.339 percentage point). It proposed a direction 22 times and actually changed 12 decisions: **9 repaired and 3 spoiled**. Its exact oracle on those same proposals is **55.021%**, well below 60%.

| Same origins | TWIN | Fresh pulse | Delayed by two joint sessions | Persistent term-curve level |
|---|---:|---:|---:|---:|
| All, 1,826 | 54.521% | 54.860% | 54.317% | 51.775% |
| 2020, 366 | 56.696% | 57.906% | 56.784% | 53.084% |
| 2021, 364 | 55.838% | 56.119% | 55.570% | 51.133% |

The month-by-TWIN-direction schedule witness preserved the exact 12 flip counts on eligible sessions. **15 of 2,048** placebo schedules matched or exceeded +0.339 point; 95th percentile was +0.119 point. That passes the protocol's **follow-up** screen, not an independence or significance claim across the entire research program. Only five real flips fell in 2020–21 with four and one repair respectively, no harms; the other seven account for four repairs and all three harms. Small support, previously explored years and correlated event labels limit inference. Do not rank this variant as a validated model or tune its five-session condition using this panel.

[Protocol](PROTOCOL.md) f2005078b142c72d7d4af8503db5eba63c8eb3be. The two cash indices share 1,763 dates; 1,258 forecast origins were calendar-eligible. Each input is delayed to date+2 UTC calendar days; [Cboe daily data](https://www.cboe.com/tradable_products/vix/vix_historical_data/) do not certify its first receipt by this strategy. No VIX futures series is used. Placebo is specific to this one locked rule. Further test should fix the same pulse and assess it on a separate earlier BTC panel if clocks and an unchanged causal reference can be qualified; do not open the 2022–26 reserve. A second venue at the same timestamps would be a measurement check, not an independent time-period validation. Two byte-identical [aggregate runs](metrics.json), [code](run.py), Python 3.12.16 and NumPy 2.3.5. Run `OPENBLAS_NUM_THREADS=1 python run.py /path/to/authorized/archive`. No source-price data or per-origin forecasts published.