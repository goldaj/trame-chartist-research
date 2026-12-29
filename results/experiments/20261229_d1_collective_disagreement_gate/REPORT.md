# J+1 · Collective disagreement gate: identity does not rescue the selector

[Preregistered protocol](PROTOCOL.md) · [Code](run.js) · [Metrics](metrics.json). Commit fc368c5779bc57221cd1d759ef6dc3f1f8684361 was published before calculation. The labels in code are TABLE-COUNT (COUNT-TABLE in the protocol, same estimator) and matching SHIFT7 controls. Parent results reproduced exactly (270/270 BA), 36 new evaluations, 306 total. Source restricted to 2012–2021, FNV-64 checked. 26,825 fixtures, 116 feature prefixes, 504 parent online causality checks, 504 fixed gate prefix checks. For the new gate, MONITOR outcomes are structurally absent from the prediction function, which takes only a fixed CAL fit and each origin's head vector; the prefix check does not need to mutate their labels. Two complete exact result replays in 33.253 and 33.773 s. Post-processing balanced weights derived from aggregate class totals only: the reported weighted repair fraction is Σ(R_c / (2 N_c)) / Σ(possibleR_c / (2 N_c)), and the damage fraction uses D_c and possibleD_c in the same formula. No further model fit.

| MONITOR | LAST BA | Count logit | Identity logit | Count table | Unseen exact vote patterns (n/N) |
|---|---:|---:|---:|---:|---:|
| 2015 | 44.059% | 54.212% | 50.508% | 52.135% | 250/365 |
| 2016 | 46.932% | 53.874% | 53.874% | 51.383% | 244/366 |
| 2017 | 53.403% | 46.597% | 46.597% | 46.044% | 328/365 |
| 2018 | 55.632% | 44.368% | 44.368% | 50.320% | 321/365 |
| 2019 | 48.995% | 50.739% | 50.739% | 48.248% | 337/365 |
| 2020–21 | 57.362% | 57.362% | 57.362% | 52.983% | 595/731 |

### Recent 731 origins

| Estimator | BA | Lower absolute | Lower gain vs LAST (pp) | R/D class 0 | R/D class 1 | Weight repaired / harmed among accessible |
|---|---:|---:|---:|---:|---:|---:|
| COUNT-LOGIT | 57.362% | 54.311% | 0.000 | 0/0 | 0/0 | 0.000% / 0.000% |
| COUNT-LOGIT-SHIFT7 | 42.938% | 39.801% | -20.668 | 125/206 | 190/208 | 100.000% / 100.000% |
| ID-LOGIT | 57.362% | 54.311% | 0.000 | 0/0 | 0/0 | 0.000% / 0.000% |
| ID-LOGIT-SHIFT7 | 42.938% | 39.801% | -20.668 | 125/206 | 190/208 | 100.000% / 100.000% |
| TABLE-COUNT | 52.983% | 49.661% | -8.216 | 41/71 | 77/76 | 37.125% / 35.415% |
| TABLE-COUNT-SHIFT7 | 48.990% | 46.275% | -12.735 | 65/140 | 136/113 | 62.961% / 61.718% |

Both fitted logits exactly fall back to LAST on every recent origin (zero repairs or harms), even with expert identity. Both shifted controls invert LAST wherever any expert disagrees (315 repairs, 414 damages). The count table corrects 118 errors but adds 147; even its paired lower gain against the shifted table is −0.883 pp. 595/731 recent exact head signatures were absent in CAL, despite just 12/731 unseen count/side cells. This is a support limitation, not a proof that a particular unseen pattern is unlearnable. Identity and count obtain identical BA in five of six windows (class-specific R/D also agree in those windows); in 2015 identity is worse than count. The positive lower bounds against LAST occur on 5/36 rows, all only in 2015–16, and none beats all controls. 0/36 nominal BA≥60%, 0/36 absolute lower≥60%. The earlier historical H1 audit also cautions that count-based filtering loses correct isolated votes.

**Interpretation:** collective disagreement alone is not a causal indicator of LAST mistakes in the tested specification. Do not select a different lambda or threshold based on these results. No promotion, no reserve opened, no profitability claim. The oracle capacity requires an independent discriminating source with sufficient coverage, not just larger expert alphabets. Next work can investigate causally available continuous pre-outcome information and match the repair/damage and prevalence witnesses; do not transport this failed gate solely to accumulate experiments.

Reproduction: `node run.js <pinned BTC daily CSV through 2021>`. No raw prices, individual predictions or model weights published.
