# J+1 sign contrast in the tails of intraday changes

From the last fully closed UTC day use 48 half-hour changes. Contrast mean direction among the largest twelve absolute changes with the smallest twelve (stable time order for ties). The baseline features are daily sign frequency and the share of variation in the upper quartile. A fixed circular shift of the signs leaves that frequency unchanged and breaks the alignment of signs to their own magnitudes. Fit only on 2019, apply a fixed ridge logit adjustment to TWIN, and evaluate on the same 731 origins in 2020–21. The reserve was not loaded.

| Variant | Balanced accuracy |
|---|---:|
| TWIN | 56.317% |
| Frequency and variation share | 54.282% |
| Aligned tail signs | 54.233% |
| Rotated tail signs | 50.924% |

The aligned version corrected 43 mistakes and spoiled 59 initially correct decisions (−2.084 percentage points; calendar-week paired bootstrap 95% interval [-4.654,+0.719]). Both annual point differences against TWIN are negative. Beating the rotated control does not translate into improvement against the baseline. Do not retain this representation. Report contains no row-level predictions.
