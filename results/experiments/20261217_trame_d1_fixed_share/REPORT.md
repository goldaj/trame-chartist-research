# BTC J+1: causal expert reweighting did not improve TWIN

After each label became available to the replay, fixed-share adjusted the probabilities of six frozen experts; the label was fed back only once, behind a full additional UTC day. The future-label perturbation check confirmed no changes to preceding forecasts. All methods were scored on the same 731 next-day outcomes.

| Model | Balanced accuracy | Paired change (pp), weekly 95% interval | Repairs / harms |
|---|---:|---:|---:|
| Unchanged TWIN | 56.317% | reference | 0 / 0 |
| Fixed-share replay | 55.894% | −0.423 [−2.153, +1.322] | 19 / 21 |
| Exponential weights, no sharing | 55.443% | −0.873 [−2.596, +0.887] | 19 / 24 |
| Fixed equal mixture | 56.044% | −0.273 [−2.018, +1.476] | 19 / 20 |

The fixed-share panel gained 0.928 pp in 2020 and lost 1.926 pp in 2021. Its median largest expert weight was 17.29% versus 16.67% under uniform weights, so it only reallocated mildly in this panel. The fixed mean still performed slightly better, while no-sharing was also below TWIN. No conclusion that online learning is generally useless; this experiment provides no reason to deploy or to tune the share rate on the same monitor. No 2022–2026 data accessed.

Protocol frozen at 57beb32653f0cb3e24b29f341160c1f269eda148. Reproduce with `python run.py <pre-2022-TWIN-npz>`. 4,096 paired weekly draws, seed 83641. Frozen per-origin probabilities are not published.
