# H+1 record breaks in matching ten-minute phases

Use six ten-minute blocks from each of the last three fully closed hours. Mark a block in the most recent hour when its absolute return exceeds the maximum for its same phase over the other two hours. Encode the frequency and signed normalized return of record-breaking blocks. A fixed circular rotation of the phase thresholds is the matched control. A pooled median threshold is a simpler comparator, but its activation rate is not matched, so it does not isolate chronology. The latest-hour-only reference removes these thresholds entirely. Fit on 2019 with train-only scaling and a fixed logit adjustment. Test all variants on the same 17,520 2020–21 hours; the reserve was not loaded.

| Variant | Balanced accuracy |
|---|---:|
| CUT | 55.308% |
| Latest hour only | 54.487% |
| Same-phase breaks | 54.500% |
| Rotated phase thresholds | 54.675% |
| Unphased median comparator | 54.442% |

Same-phase marks correct 393 CUT mistakes and spoil 541 initially correct decisions (−0.808 pp, paired day-bootstrap 95% interval [-1.138,-0.480]). Rotated thresholds score better than matched phase thresholds but still below CUT; not a deployable gain. No variant is retained.
