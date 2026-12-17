# Equity versus index option put/call pressure

**Decision: do not promote.** On matched 2018 and partial 2019 BTC data, the Cboe equity-minus-index ratio feature did not improve CUT or TWIN. Fit rows are 2017 only. Neither the 2022–2026 reserve nor live trading was touched.

| Horizon | Test rows | Unchanged reference | Reference refit | With Cboe spread | Five-session-old spread |
|---|---:|---:|---:|---:|---:|
| H+1 | 15,457 | 57.107% | 57.019% | 56.942% | 56.614% |
| J+1 | 645 | 51.340% | 51.824% | 50.304% | 50.701% |

Balanced accuracy, always on the same within-horizon rows. H+1: −0.332 point in 2018 and +0.058 in 2019; pooled −0.165 point with paired 90% interval [−0.450,+0.121]. It changed 682 decisions (330 repairs, 352 harms). J+1: −0.848 and −1.316 points respectively; pooled −1.036 points [−3.387,+1.237] and changed 67 decisions (30 repairs, 37 harms). The lower percentile is the one-sided 95% bound. The fresh feature beat its stale witness at H+1 but not the unchanged reference; J+1 did not beat either. These older matched reference figures are not the global reference results.

The Cboe [equity](https://cdn.cboe.com/resources/options/volume_and_call_put_ratios/equitypc.csv) and [index](https://cdn.cboe.com/resources/options/volume_and_call_put_ratios/indexpc.csv) files yielded 3,253 matched exchange sessions ending 2019-10-04. We recomputed ratios from unrounded contract totals, verified call plus put against total, and used a conservative 00:00 UTC second-calendar-day availability assumption, not a verified historical release timestamp. The last evaluated BTC close is 2019-10-07 00:00 UTC. In the control the feature values come from five older exchange sessions but have the same model input timestamps as the main study. Cboe calls this period preliminary reported volume, not cleared volume; no cash, directional position or sentiment claim follows from gross contract counts.

[Predeclared protocol](PROTOCOL.md) · [Code](replay.py) · [Metrics and source hashes](metrics.json)
