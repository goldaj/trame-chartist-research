# H+1 closed-hour sign phrases against a trailing dictionary

Map each minute return to negative, flat or positive. Use add-one counts for the 27 overlapping three-symbol words in the three completed hours prior to the most recent completed hour. Encode mean surprisal in the newest completed hour and mean surprisal weighted by the last sign of each newest phrase; this describes the observed past, not the next hour's phrases. Compare to the newest hour's sign mixture alone and to a fixed permutation of historical signs before building the dictionary. The permutation preserves the historical one-symbol frequencies and leaves the newest hour unchanged. Fit on 2019; test identical 17,520 2020–21 origins. The reserve was not loaded.

| Variant | Balanced accuracy |
|---|---:|
| CUT | 55.308% |
| Last-hour sign mix | 54.962% |
| Ordered-history trigram novelty | 54.878% |
| Permuted-history trigram novelty | 54.829% |

Ordered context corrected 387 CUT mistakes and spoiled 473 correct calls, -0.430 points (paired day-bootstrap 95% interval [-0.758,-0.136] pp). The dictionary does not improve the simpler sign mixture or CUT. This fixed local sign dictionary is not retained; the result does not address every variable-length grammar.
