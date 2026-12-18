# What the recent order controls say

This is a fixed descriptive audit of the seven most recent **available paired studies chosen for coverage of distinct controls** (not an exhaustive search, not a pooled test). Each row compares identical origins within its study; different DEV/MONITOR panels and horizons are never pooled. No new labels were read and the 2022–26 reserve stays closed.

| Panel | Representation | Real order | Order control | Frozen reference | Real minus control, pp |
|---|---|---:|---:|---:|---:|
| H+1 DEV 2019 | [Harmonic phase](https://github.com/goldaj/trame-chartist-research/blob/c4eb8604e6346202f1276fb955ec67ae124e26f1/results/experiments/20261218_h1_harmonic_phase_dev/REPORT.md) | 56.830% | 56.980% | 57.282% | −0.150 |
| H+1 DEV 2019 | [Price path hulls](https://github.com/goldaj/trame-chartist-research/blob/1375a1b78c8a05cae7c4b575e7eaa67a52144cfe/results/experiments/20261218_h1_path_hull_dev/REPORT.md) | 56.854% | 56.872% | 57.282% | −0.018 |
| H+1 DEV 2019 | [Ordered excursions](https://github.com/goldaj/trame-chartist-research/blob/a712ba5956e34eb7ea7aed0ba79830483a920dcf/results/experiments/20261219_h1_causal_excursion_order/REPORT.md) | 57.598% | 57.573% | 57.282% | +0.025 |
| J+1 DEV 2019 | [Dyadic coarsening](https://github.com/goldaj/trame-chartist-research/blob/f13ab3fb954156e4fd63fbe26defcad0835b9634/results/experiments/20261219_d1_dyadic_sign_coarsening/REPORT.md) | 51.426% | 51.061% | 52.500% | +0.365 |
| J+1 MON 2020/21 | [Quantile transport](https://github.com/goldaj/trame-chartist-research/blob/3d3abf4438be801688f0830071aa184c537ce8ea/results/experiments/20261218_d1_quantile_transport/REPORT.md) | 47.332% | 51.135% | 56.317% | −3.803 |
| J+1 MON 2020/21 | [Upper/lower wick lead-lag](https://github.com/goldaj/trame-chartist-research/blob/0dd36aade3a78a7069baad4a7bf7bb116c802bb3/results/experiments/20261218_d1_wick_lead_lag/REPORT.md) | 49.036% | 49.697% | 56.317% | −0.661 |
| H+1 MON 2020/21 | [Wick-volume timing](https://github.com/goldaj/trame-chartist-research/blob/07991183986a22bec3b55d18d08563fa2d6607d0/results/experiments/20261218_h1_wick_volume_dose/REPORT.md) | 54.951% | 55.037% | 55.308% | −0.086 |

The selected real-order representation beats its control in **2 of 7** rows and the frozen reference in **1 of 7**, but no row clears the study's promotion gate. These are counts of selected, related diagnostic reports, not a success rate over independent hypotheses. The two positive-control differences have paired lower bounds below zero: excursions vs reversal **−0.168 pp**, coarsening vs permutation **−4.434 pp**. Coarsening also loses to TWIN and to its static refit.

**Most informative comparison:** in excursions, the ordered and reversed variants both beat the static refit descriptively. The real path beats the static fit by **0.619 point**, but gains only **0.025 point** over the backward witness. That separates a possible representation improvement from evidence that the actual chronology, rather than shared geometric information, is predictive. It doesn't establish that the symmetric part predicts independently of CUT.

## What to try next

1. Stop iterating on phase, hull, wick and calendar timings solely because an individual control scored poorly. Those failures do not imply that all time-series order is noise.
2. Before expensive fitting, score a synthetic positive/negative control with the same representation type; verify that the placebo preserves the state variables under test and breaks the intended direction/asymmetry.
3. For the next new study, prioritize **incremental information**, such as a genuinely independent venue or timestamped non-price source, and retain a matched static baseline, a clock-matched placebo, and exact class-weighted net corrections relative to CUT/TWIN on the same dates. Compare a frozen single candidate on a distinct historical panel before treating it as confirmation; do not unlock the reserve for exploration.
