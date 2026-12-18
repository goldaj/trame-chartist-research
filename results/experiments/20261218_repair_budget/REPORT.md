# How many forecast decisions must change to reach 60%?

This is a noncausal feasibility diagnostic followed by a separate causal test. No 2022–26 reserve data are read. The decision references are CUT at H+1 and the TWIN additive head at J+1 (the archive key is `additive`, not the weaker `twin` variant).

| Monitor, 2020/21 | H+1 | J+1 |
|--|--:|--:|
| Reference balanced accuracy | 55.308% | 56.317% |
| Origins | 17,520 | 731 |
| Fewest perfectly chosen edits to reach 60% | 804 | 25 |
| At 5% edit budget, minimum correct changes | 839 / 876 (95.8%) | 30 / 36 (83.3%) |
| At 10% edit budget, minimum correct changes | 1,268 / 1,752 (72.4%) | 47 / 73 (64.4%) |
| At 2% edit budget | Impossible | Impossible |

The minimum counts give the editor optimal hindsight class allocation; a deployable method gets no such advantage. To compute them, use class weights 1/(2N_c), add that weight for repairing a mistake or subtract it for damaging a correct call. For a fixed number of changes in each class, assigning successful corrections to the rarer class first minimizes how many successes are needed, subject to the available errors and correct calls in each class. Enumerate the class split. In 2021 alone, H+1 needs 535 perfectly selected changes, so even 100% success across 5% of the origins cannot reach 60%. Year-specific diagnostics are in the JSON file.

**Causal control:** a ridge correction uses the interquartile spread of seven fixed comparator margins, alone or with majority polarity. Train-only scaling and fitting, no constant direction. At H+1, the spread-only change reached 55.313% (3 repairs, 2 harms; daily-block interval for lift −0.019 to +0.028 pp); spread and vote reached 55.102%. At J+1 the spread-only rule did not change any decision, and spread plus vote fell to 55.943% (7 repairs, 9 harms). All models together repaired zero of the baseline errors unanimous across their respective fixed banks on the monitor (4,343 H+1; 181 J+1). The small H+1 change is not a validated improvement.

Reproduce with `python run.py PATH_TO_TRAME_RECOVERY`. Inputs are frozen with source digests and raw origin-level data are not included in this report.
