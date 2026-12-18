# BTC H+1: directional persistence after verified Fed release times

A fixed descriptive probe on 18 dated [FOMC statements](../../../research/macro/20261218_fomc_2020_2021_statement_clock.md). At one hour after the labeled release, predict the same direction as that completed hour; compare against CUT on the same labels, and repeat through six forecast hours. Same weekday/hour calendar references at ±7 and ±14 days, same year, actual pulse windows excluded. No training or threshold tuning; raw paired accuracy counts, not a population-wide estimate.

- First forecast: persistence **10/18** vs CUT **8/18**; +8 repairs, −6 harms. Regular releases: 10/15 vs 5/15. All three irregular releases: 0/3 vs 3/3, and all their first labels were down. The subsets are too small for a stable conclusion.
- Across six hours: persistence **48/108** vs CUT **59/108**, 38 repairs and 49 harms. Calendar controls over six hours: **211/432** vs **228/432**. A pulse benefit is not sustained.
- Even perfect changes in all 108 pulse decisions cannot close the previously quantified hourly gap to 60%.

Only exact timestamp keys joined within the already frozen 2020/21 monitor. The guard checks that both the target and prior settled hour exist, without incorrectly assuming every hour in the whole historical bank is present. No reserve accessed, no live trading claim.

Run `python run.py PATH_TO_FROZEN_H1_NPZ PATH_TO_STATEMENT_CLOCK_CSV`. The report uses only aggregated counts.
