# A more divergent challenger made more changes, not better decisions

The challenger was chosen on 2017–2019 for disagreement alone, without looking at outcomes. This selected the `min15` grammar for H+1 (32.03% fit disagreement) and the `daily` model for J+1 (26.85%). They are different panel columns, not new independent market data.

| BTC horizon | Test rows | Reference | High-margin challenger | Every disagreement |
|---|---:|---:|---:|---:|
| H+1 | 17,520 | 55.308% | 54.496% | 53.512% |
| J+1 | 731 | 56.317% | 55.388% | 51.144% |

Balanced accuracy, fully matched and with no abstention. H+1 high-margin reversed 2,435 calls (1,146 repairs, 1,289 harms); changed performance by −0.812 points, paired weekly-block 90% interval [−1.258,−0.344]. It lost in both 2020 and 2021. Its lift is at percentile 52.95 of the action-count, month and benchmark-direction matched random witness, essentially its median.

J+1 high-margin reversed 43 days (18 repairs, 25 harms), −0.928 points overall, interval [−2.507,+0.596], also negative in both years. It is at percentile 85.05 against the matched witness; more favorable selection among its own disagreements does not create positive gain versus TWIN. The unfiltered challenger damages both horizons more.

This resolves the immediate weakness of the majority gate (too few changes) but shows why simple diversity should not be equated with useful information. Seek new inputs that offer *correct* reversals; do not make overrides more frequent without a separate reason. 2022–2026 remains closed.

[Predeclared protocol](PROTOCOL.md) · [Code](replay.py) · [Metrics](metrics.json)
