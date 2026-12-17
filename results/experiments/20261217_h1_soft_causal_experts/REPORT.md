# BTC H+1: soft online expert weights

Partition-free replay of four existing frozen experts (CUT, min15, only_shape, whole), no constant votes. For each hour compare equal weighting, exponential weighting by fixed TRAIN average Brier loss, and two causal replay means with 48-hour and 14-day exponential half lives. Weight equals exp(−30 times mean loss) normalized over four members. Predict by comparing the convex combination of raw probabilities with the shared original prior. No new parameter selection, refitting experts or tuning against the monitor.

Exactly 26,280 pre-2020 TRAIN rows and 17,520 2020/21 MONITOR rows in the hash-locked bank. For target close t, issuance is t−3600, so only labels with target-close time no later than issuance update the expert weights. Current-answer access forbidden. No post-2021 data loaded. Daily paired intervals from 1,000 draws (seed 172046).

| Rule | Balanced accuracy | Paired delta to CUT (pp) | Brier loss |
|---|---:|---:|---:|
| Original CUT | 55.308% | 0 | 0.246232 |
| Equal | 54.856% | −0.452 | 0.246447 |
| Fixed TRAIN | 54.849% | −0.459 | 0.246424 |
| Online 48 h | 54.934% | −0.374 | 0.246418 |
| Online 14 d | 54.911% | −0.397 | 0.246417 |

Online 48 h versus CUT: 711 repairs / 778 harms, 95% CI −0.839 to +0.052 pp; both years below CUT. Relative to the equal mixture, 48 h adds +0.078 pp (paired interval −0.020 to +0.182), 14 d adds +0.055 (−0.018 to +0.137). The online estimates barely shift mean weights away from 25%; neither demonstrates a stable gain even over equal mixing. Raw Brier loss and balanced accuracy both favour original CUT. No selection, no adoption, no 60% confirmation.
