# J+1: recency weighting did not improve two-vote selection

The [frozen protocol](PROTOCOL.md) was committed at d9889d2919bd932d2b5bc2fa14839e8385fdd174. Same 365 router training days and 363 historical 2021 monitoring days; no new fit of the four experts on MONITOR. Each update only uses labels whose timestamp is strictly earlier than the current prediction origin.

| Rule | Balanced accuracy | Paired change vs TWIN | Repairs / harms |
|---|---:|---:|---:|
| TWIN | 55.711% | reference | 0 / 0 |
| Pooled full-history gate | 56.098% | +0.387 pt | 35 / 34 |
| Pooled 90-day half-life | 54.402% | −1.309 pt | 26 / 31 |
| Pooled 180-day half-life | 55.817% | +0.106 pt | 34 / 34 |

The 90-day primary worsened both halves (−1.111 and −1.621 pts), with a paired UTC-week interval [−5.303,+2.430] pts. The 180-day secondary underperformed the full-history control and changed sign between halves. The full-history control happened to reproduce all 69 original two-vote flips; its small apparent gain is not independently confirmed. Recency weighting does not satisfy the prespecified retention criteria. This is a gate-specific negative result, not a conclusion that learning after the response never helps.

Replay `python replay.py /path/to/shape-union-input /path/to/frozen-trame-artifacts`. The inputs are SHA-pinned and all episodes precede 2022. The reserve stayed closed. No orders.
