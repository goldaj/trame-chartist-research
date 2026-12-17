# Can we turn the oracle roster into a real decision rule?

**No gain sustained.** Freeze the single nonconstant experts selected on 2017–2019 in the [roster comparison](../20261217_trame_oracle_roster_coverage/REPORT.md): `min15` against CUT at H+1 and `daily` against TWIN at J+1. Retain the baseline outside disagreements. Train a no-tuning logistic classifier on the 2017–2019 archived, chronological expert forecasts (digest checked); evaluate once on the same 2020–2021 monitor. Features are absolute probability margins versus their archived priors, prior level, baseline direction, and recent relative hit rates computed strictly before the target of the forecast. The last observed outcome is available when forecasting the next one. This is a gate comparison conditional on the frozen prediction banks, not a fresh audit of how those banks were trained.

| Horizon | Baseline | Primary gate | Recency only | Primary repairs / harms | Primary delta, paired 95% block interval |
|---|---:|---:|---:|---:|---:|
| H+1 (17,520) | 55.308% | 55.311% | 55.347% | 130 / 133 | +0.004 pp [−0.179, +0.187] |
| J+1 (731) | 56.317% | 53.834% | 52.667% | 59 / 69 | −2.482 pp [−5.211, +0.424] |

H+1 gains +0.118 pp on 2020 but loses −0.112 pp on 2021. Its pooled gain is within a randomized null with identical flip counts by year and baseline direction, on disagreements only. J+1 loses in both years (−3.536 and −2.101 pp), also inside its matched null. The 500 circular block replications use 168 hours or 28 daily rows. The daily sample is too small to extrapolate any threshold.

A correct decision was available with the true answer on enough disagreements to reach 69.24% / 69.92% with these very same experts. The historical causal gate does not identify those decisions. Neither doubling the roster nor tuning the split on the monitor addresses this. The useful next test is a genuinely new observable that predicts which side of a disagreement is right; compare first against a matched witness. The reserve 2022–2026 remains closed.

Run `python replay.py /path/to/trame-btc`. No raw market data or individual outcomes are published.
