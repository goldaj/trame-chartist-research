# J+1 signed persistence across three half-hour moves

Use every overlapping triplet of half-hour changes in the last fully completed UTC day. The token feature is the product of the three signs, averaged with total absolute triplet movement as weight. This distinguishes odd from even sign parity, not necessarily a trend. The newest daily net change normalized by absolute variation is the simple comparator. A fixed within-day permutation preserves the same 48 moves but disrupts triplet chronology. Fixed regularization and train-only scaling use 2019; test the same 731 origins in 2020–21. The reserve was not loaded.

| Variant | Balanced accuracy |
|---|---:|
| TWIN | 56.317% |
| Normalized daily net | 56.464% |
| Actual ordered triplets | 57.573% |
| Permuted triplets | 57.009% |

The actual token corrects 76 TWIN mistakes and spoils 66 initially correct calls, the same raw counts as the permuted arm. Against TWIN the ordered gain is +1.256 pp (calendar-week bootstrap 95% interval [-1.895,+4.207]). Annual differences are +3.140 pp in 2020 and -0.122 pp in 2021. Thus it is not retained and does not reach or confirm 60%. The single permutation is an order-breaking control, not a significance test for ordered versus shuffled. A fresh pre-specified chronological replication is needed before treating this as evidence of a stable signal.
