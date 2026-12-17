# Selecting actual switch times did not add value in the paired test

The two nonzero-switch updated policies from the preregistered paired-disagreement experiment were compared with label-blind random choices using **the same number of switches per UTC month and baseline direction**. Only originally available disagreement dates can be sampled.

| Policy | Switches | Actual change | Matched-null median | Middle 95% of random rules | Actual percentile |
|---|---:|---:|---:|---:|---:|
| H+1 30-day decay | 109 | −0.109 pp | −0.017 pp | −0.120 to +0.086 pp | 4.7th |
| J+1 online count | 24 | −0.846 pp | −0.570 pp | −1.397 to +0.533 pp | 21.4th |

Actual deltas are inside the corresponding descriptive intervals and below the matching null median. This is stronger evidence against these routes than comparing to a random rule with merely three J+1 switches, but it does not estimate a general p-value for all TRAME experiments. The month/direction exposure is conditioned on observed actions, and the historical data were reused. The result concerns **which dates were switched**, not whether a different intervention budget, feature set, or model can ever work. No new recommendation, no reserve or trading.

[Preregistration](PREREG.md) · [Code](pilot.py) · [Metrics](metrics.json).
