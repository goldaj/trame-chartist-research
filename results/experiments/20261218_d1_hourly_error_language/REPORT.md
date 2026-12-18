# BTC J+1: settled hourly momentum errors do not improve TWIN

**Decision: do not promote.** Hourly forecast errors from the previous complete UTC day add no net benefit to this daily predictor. Their actual order beats the shuffled-error control descriptively, but ties the simpler error summary overall while moving results in opposite directions between years.

| Arm | Balanced accuracy | 2020 | 2021 | Fixes / regressions vs TWIN |
| --- | ---: | ---: | ---: | ---: |
| TWIN | 56.317% | 56.652% | 55.698% | 0 / 0 |
| Static movement | 54.855% | 56.264% | 52.838% | 42 / 55 |
| Static plus error summary | 54.157% | 55.210% | 52.516% | 43 / 60 |
| Ordered error language | 54.157% | 54.736% | 53.051% | 43 / 60 |
| Permuted error positions | 52.428% | 51.702% | 52.729% | 68 / 97 |

For the ordered arm, lift against TWIN was −2.160 percentage points, paired weekly-block 95% interval [−4.623, +0.397]. Versus static movement, −0.699 points [−2.360, +0.942]. Both ordered and summary arms change 103 TWIN decisions, but their equal aggregate score does not mean they make identical predictions.

[Protocol](PROTOCOL.md) frozen at `5b039ec002eb64e3a2544726e55fa1ec85939f5e`, and [runner](run.py) frozen before the test at `7ddd39f613954d121d5a71a55401018e9b2debc3`. [Metrics](metrics.json) record 1,092 train and 731 monitor origins with independently matched direction labels; the official midnight marker passed at all three anchors. Replay with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <pre-2022 corpus directory> <frozen TWIN bank>`. The inner momentum rule uses only one predecessor observed at each hourly forecast; its 24 settled errors are summarized after the last closes, before the next daily target. No trading, reserve access, or promotion.
