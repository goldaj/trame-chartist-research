# The daily +0.45 pp is not unusual under matched reallocation

The [earlier rule](../20261217_trame_vote_transition/REPORT.md) switched 26 of 731 dates, repairing 15 and harming 11. The observed +0.453 pp is compared here with a [frozen diagnostic](PROTOCOL.md) that reallocates the exact same number of flips within year, baseline direction and TRAIN-derived margin bin. No new direction model, no independent validation and no reserve access.

- **All eligible forecast disagreements:** 4,096 distinct random allocations; **1,633 (39.9%)** equal or beat the rule. Median +0.178 pp; central 95% of random deltas [−0.650,+1.281] pp.
- **Only disagreements on which TWIN changed direction:** there are just **27 eligible dates for 26 actual flips**, with only **four** reallocations after stratification. The numerical 75.4% tie-or-better share is not informative given this degeneracy. In this panel the precise transition token is almost the same as “flip on any disagreement when TWIN has just changed direction.”
- Repairs/harms by year: 5/4 in 2020, 10/7 in 2021. By baseline direction: 10/7 when TWIN says down, 5/4 when it says up.

**Decision:** don't promote or tune variants on these dates. The observed edge looks ordinary against the broad matched allocations, and the proposed “who changed” refinement barely changes the parent rule here. A fresh, preregistered sample would be needed to say more. The placebo percentile is descriptive, not a significance claim under serial exchangeability. [Runner](run.py) pins the input-array hash and random seeds; [metrics](metrics.json) include exact support sizes.
