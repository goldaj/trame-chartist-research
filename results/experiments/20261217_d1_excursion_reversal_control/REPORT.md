# J+1 excursion recovery versus chronology controls

Represent the last completed UTC session as twelve two-hour returns. Find the largest absolute displacement from the opening price (first tie), then encode the signed move from that point to the close and its interaction with the locked TWIN score. Reverse or permute the same blocks as controls; both preserve return magnitudes and net move. A smaller reference uses only net move and peak single-block magnitude. Fit fixed logit offsets with train-only scaling on 365 days in 2019. Compare the same 731 monitor days in 2020–21. The reserve was not loaded.

| Variant | Balanced accuracy |
|---|---:|
| TWIN | 56.317% |
| Magnitudes only | 56.948% |
| Actual path | 54.895% |
| Reverse path | 55.364% |
| Permuted path | 55.012% |

The actual token made 72 corrections and 80 new errors, a change of -1.422 percentage points (paired week-bootstrap 95% interval [-4.830,+1.684]). The magnitude-only reference gained +0.631 pp [-1.861,+3.171]; it gained in 2020 but lost in 2021, so it is not promoted or used to select further parameters on this monitor. The score for the exploratory path does not support chronology in this representation. See run.py and metrics.json.
