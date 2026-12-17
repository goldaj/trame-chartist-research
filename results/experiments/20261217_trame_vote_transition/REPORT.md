# The first disagreement after a baseline flip: exploratory only

A selector may detect **who changed their mind**, not just whether two models now disagree. This test froze the grammar and selection rule in [the protocol](PROTOCOL.md) before calculation. The forecasts, target labels, and paired comparison are the previous BTC banks on 2017–2021 only; reserve 2022–2026 was not accessed.

| Frozen selection | Monitor count | Balanced accuracy vs reference | Repairs / harms | Paired interval (pp) |
|---|---:|---|---:|---:|
| H+1: three contiguous disagreement votes, expert `min1` | 17,520 | 55.264% vs CUT 55.308% | 14 / 22 | [−0.120, +0.024] |
| J+1: disagreement first appears because TWIN changes while `delayed` does not | 731 | 56.770% vs TWIN 56.317% | 15 / 11 | [−0.977, +1.832] |

For J+1 the directional tendency is positive separately in 2020 (+0.151 pp) and 2021 (+0.789 pp), but it comes from 26 decisions; the paired interval crosses zero widely. TRAIN lifts for the frozen J+1 gate over 2017, 2018 and 2019 were +0.906, +0.541, +0.332 pp on 19, 14 and 11 switches respectively. Seven unique eligible challenger vectors per horizon were screened. The static always-switch comparator finds no rule qualifying on all three TRAIN years at either horizon, and otherwise leaves the baseline unchanged. The other dynamic variants also fail this threshold. All rules are offline, no newly observed labels are used at decision time, and exact consecutive target clocks are required for the votes used by the rule. The static control uses the stricter two-lag continuity mask. Resampling wraps within each frozen two-year sample and uses paired circular observation blocks; this is descriptive, not a multiple-testing-corrected discovery.

**Decision:** no promotion on either horizon. The daily gate is eligible for a separately preregistered replication if a genuinely independent sample is authorized; more variants on this same sample do not constitute confirmation.

Reproduce: `python pilot.py /path/to/forecast-bank-root > metrics.json`, Python 3.12.16 and NumPy 2.3.5. Input checks are embedded in the code; only aggregate metrics and source are published. Raw forecast hashes and full phase definitions are cross-referenced by the [oracle-bank audit](../20261217_trame_oracle_unique_support/REPORT.md). Runner SHA-256 `6cb11e39ee807ceaa6780aed7a4f65b5f00e3f47673943c341caf5c8c45d54d2`; output `ab2120b7c1b62f974a1e9bae36e1c234705994f1662034b58a94fc3b1534c8d9`.
