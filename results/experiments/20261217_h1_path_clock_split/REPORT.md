# H+1 movement-clock split: no improvement

A token divides the last completed hour by market activity instead of wall time. Place its split at the first bar that consumes half of the total absolute minute log return, clipped to bars 1–59. Flat paths use bar 30 and a zero directional contrast. Contrast the signed net move after the cut with the signed net move before, normalized by total absolute movement. The position of that split interacts with the CUT score. Controls retain that same clock-position term while placing the directional split at minute 30 or at the mirror of the dynamic cut. An age-only fit drops the contrast.

The split is computed entirely from the already closed hour: this is not a forecast made halfway through the hour. The 2019 TRAIN has 8,760 origins; the 2020/21 MONITOR has the original 17,520 H+1 origins with paired CUT predictions. Bitstamp inputs are restricted to pre-2022 yearly files, no reserve read. Fully predetermined ridge 0.05, TRAIN-only normalisation, fixed seeds and day-block paired intervals (1,000 draws). No model selection, no abstention and no change of target. The two comparison cuts isolate location from the shared position predictor; they are not independent assets.

| Model | Balanced accuracy | Paired delta (pp) | Repairs/harms |
|---|---:|---:|---:|
| Original CUT | 55.308% | 0 | 0/0 |
| Dynamic position only | 55.309% | +0.001 | 5/5 |
| Half-movement split | 54.970% | −0.338 | 290/349 |
| Fixed minute 30 | 54.979% | −0.329 | 364/421 |
| Reflected half-movement split | 54.996% | −0.311 | 384/438 |

The dynamic cut differs from minute 30 in 16,065 monitor hours, with one flat hour. That substantial token variation does not improve the next-hour target: paired interval −0.599 to −0.065 pp, both years below CUT and both placement witnesses slightly stronger. Do not retain this grammar. The age-only tie is not a useful edge; ten decisions changed.
