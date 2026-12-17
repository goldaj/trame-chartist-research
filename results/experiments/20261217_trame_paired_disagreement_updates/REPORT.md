# Updating on settled disagreements did not beat CUT or TWIN

The selector uses only the known history of disagreements, not all recent outcomes or its own selected calls. Fixed groups are baseline direction and whether the absolute expert-margin gap exceeds its TRAIN median. No truth from the forecast being evaluated was used ahead of its close.

| Horizon | Baseline | Frozen counts | Updated at close | 30-day decay |
|---|---:|---:|---:|---:|
| H+1, 17,520 hours | 55.308% | 55.308% | 55.308% | 55.199% |
| J+1, 731 days | 56.317% | 53.927% | 55.471% | 56.317% |

At H+1 the first two gates never switch. Decay repairs 46 calls and harms 63, −0.109 points vs CUT (95% whole-week paired interval −0.235 to +0.010). At J+1, online updates repair 10 and harm 14, −0.846 points vs TWIN (−1.837 to +0.163), compared with a loss of 2.390 points for frozen counts. The daily decay score equals the baseline because it switches **zero** times: maximum effective group support is only 8.89, below the locked minimum of 12 at every daily disagreement. In contrast all 5,198 hourly disagreements satisfy that support minimum in the decayed arm.

This is evidence that the locked daily decay gate is too sparse to express a decision, not evidence that decay works at J+1. The updated daily counts reduce the damage of the frozen selector but do not validate a directional improvement over TWIN. No reserve, trading, PnL or retuning.

[Preregistration](PREREG.md) · [Code](pilot.py) · [Metrics](metrics.json). Both forecast banks are verified by exact container hash or the prior published ordered-array digest.
