# BTC H+1: using local civil clocks did not improve CUT

The [predeclared test](PROTOCOL.md) compares quarter-day and weekend tokens for New York and London with the same tokens calculated using fixed UTC−5 and UTC offsets. Both fit on 26,280 earlier hours. The matched 2020–21 monitoring panel contains 17,520 hours; 24 hours already missing from the frozen bank were not imputed. The later reserve is unused.

| Arm | Balanced accuracy | 2020 vs CUT (pp) | 2021 vs CUT (pp) | Repairs / harms |
|---|---:|---:|---:|---:|
| CUT | 55.308% | 0 | 0 | 0 / 0 |
| Margins | 55.232% | −0.053 | −0.100 | 135 / 142 |
| Fixed offsets | 54.909% | −0.433 | −0.368 | 375 / 434 |
| Civil clocks | 55.050% | −0.269 | −0.252 | 360 / 397 |

Civil clocks did slightly better than fixed offsets in both years (+0.164, +0.115 pp; pooled +0.141 pp with paired 95% interval [−0.193,+0.467]). On the 1,174 hours where the cities disagreed on daylight-saving status, civil clocks beat fixed offsets by +0.427 pp but still trailed CUT by −0.212 pp. The mismatch comparison is diagnostic only. Civil clocks trail CUT overall by −0.258 pp ([−0.584,+0.084]). The promotion criterion fails. This concerns clock tokens, not verified market sessions, session holidays, or news release timing.

[Code](pilot.py) · [metrics](metrics.json).
