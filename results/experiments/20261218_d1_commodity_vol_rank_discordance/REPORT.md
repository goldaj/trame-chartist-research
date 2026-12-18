# J+1 BTC: does percentile discordance across implied-volatility markets help routing?

Prespecified token: each market's last eligible volatility close ranked against its 20 preceding common sessions. Compare gold GVZ and oil OVX percentiles with equity VIX. Each difference becomes ±1 outside ±25 percentile points, otherwise zero; encode current token and whether it persisted across three common observations. Compare with VIX-only (level, change, age), a no-macro disagreement-margin model, and identical-token features delayed another five common closes (matched feature count). On agreement of TWIN and the daily alternative, never change the TWIN decision. Fit the switching classifier on TRAIN disagreements only; no abstentions in evaluation.

Public retrospective [Cboe daily historical files](https://www.cboe.com/tradable_products/vix/vix_historical_data/) as already frozen by the source pilot, not authenticated original tick or intraday publication vintages. Admit only complete common source date ≤ origin−2 UTC days, discard source age over five days, do not synthesize weekend quotes. Stop reading at 2022 and assert bank digest. TRAIN 1,094 origins up to 2019; MONITOR 731 days 2020–21, including 236 locked disagreements and identical origins for all arms. Paired 14-day circular-block bootstrap by year, 2,000 replicates.

| Arm | Balanced accuracy | Paired interval versus TWIN (percentage points) | Repairs / harms |
|---|---:|---:|---:|
| TWIN | 56.317% | — | — |
| Margin-only switcher | 53.249% | [−5.893, −0.404] | 70 / 79 |
| VIX features | 55.091% | [−4.089, +1.494] | 52 / 52 |
| Commodity/equity percentile discordance | 54.037% | [−4.740, +0.080] | 46 / 54 |
| Five-sessions-stale discordance | 53.360% | [−5.448, −0.607] | 43 / 56 |

Recent percentile disagreement did better than the deliberately stale control but underperformed VIX alone by 1.054 points, both years negative (paired interval [−2.257,+0.183]). No change to TWIN or the 60% conclusion. This is a fixed exploratory result, not a judgment on other exogenous market signals.

Reproduce with OPENBLAS_NUM_THREADS=1 python run.py <frozen-daily-bank.npz> <qualified-cboe-input-folder>. Prefix hashes are printed in the aggregate metrics. No source or prediction rows included.
