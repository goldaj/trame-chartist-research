# Active versus elapsed minute clock, BTC H+1

Keep the same closed-hour input, timestamps, labels and 17,520 2020–21 monitoring origins. Compare the signed normalized drift over the last 30 elapsed minutes and the last 30 positive-volume minutes (or all positive-volume minutes if fewer, never reaching back beyond the same hour). Include the amount of activity in all competing variants. A fixed circular shift of the activity mask leaves its count unchanged and disrupts its alignment with returns. Fit all residual logit adjustments on 2019 only with fixed ridge and train-only scaling. The reserve was not loaded.

| Variant | Balanced accuracy |
|---|---:|
| CUT | 55.308% |
| Activity count only | 55.302% |
| Last 30 elapsed minutes | 54.836% |
| Last 30 active minutes | 54.861% |
| Rotated activity mask | 54.830% |

Active time improves only 0.025 percentage points over the elapsed version and loses 0.447 points to CUT (paired day bootstrap 95% interval [-0.738,-0.165] pp). The active variant corrected 276 CUT errors and spoiled 359 initially correct decisions. Do not retain this particular drift token or infer a verdict on every activity-clock grammar. No assertion about whether zero-volume intervals reflected exchange outages.
