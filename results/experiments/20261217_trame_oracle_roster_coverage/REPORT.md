# Oracle-first: how much do more experts actually add?

**Exploratory hindsight coverage, not predictive accuracy.** The 2022–2026 reserve was not opened. No new model was fitted. Use the fixed pre-2022 prediction banks `exotic115` (CUT) and `daily39` (TWIN); the script checks their exact digests. Both use the archived probability-versus-prior directional threshold. The calibration 2017–2019 and monitor 2020–2021 cohorts contain 26,280/17,520 hourly labels and 1,095/731 daily labels respectively.

For each roster size, enumerate all rosters and choose the one covering the largest balanced weight of baseline errors in the calibration years; freeze this roster, then score its maximum hindsight capacity on the monitor. The oracle can change its source every forecast and keeps the baseline whenever it is correct. It needs the true label at every decision. The separate monitor-reselected oracle is a diagnostic of roster drift, not a second selection rule. No baseline decision is changed in a live simulation.

| Added experts (excluding constant) | H+1 hindsight capacity | J+1 hindsight capacity |
|---:|---:|---:|
| 0 (baseline) | 55.308% | 56.317% |
| 1 | 69.244% | 69.916% |
| 2 | 72.573% | 72.900% |
| 3 | 74.309% | 74.202% |
| 4 | 74.954% | 75.030% |
| All 7 | 75.211% | 76.507% |

Four experts cover 98.7% (hourly) and 92.7% (daily) of the balanced-accuracy-point gain available to all seven. Three daily specialists selected again with monitor answers score 74.978% instead of 74.202% for the fixed roster; four produce 76.231% instead of 75.030%. All hourly rosters shown above coincide between the two selection intervals.

**Why the constant is excluded:** when allowed, every one-expert roster selects the archived constant; that alone jumps to 77.660% hourly and 77.638% daily. This mostly shows that a label-aware router can pick a complementary sign often, not that the constant is a useful learned expert. Including it gives ceilings of 87.619% and 88.819% for the full bank. Allow both constant signs and the ceiling is trivially 100% by choosing the correct sign from the answer. These ceilings cannot be compared to 60% forecast performance.

**Next discriminating test:** fit a causal binary classifier for whether to flip the baseline only at disagreements with the frozen one-expert rosters (`min15` and `daily`), using calibration-period out-of-fold predictions instead of fitting on the monitor. Compare matched repair/harm counts and paired chronological uncertainty against a recency-only and rate-matched witness. More experts are not the first bottleneck unless this does better than a no-feature gate. This audit is specific to these two frozen banks and monitor eras; it does not negate the lower ceiling of other banks.

Reproduce with `python replay.py /path/to/trame-btc --no-constant` and omit the flag for the sentinel control.
