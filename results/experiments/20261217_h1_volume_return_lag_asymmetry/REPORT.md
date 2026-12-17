# H+1 volume versus absolute-return lag

Compare whether minute log-volume precedes absolute price motion rather than follows it, within the last completed Bitstamp hour. Use the difference between adjacent cross-products of centered sequences, normalized by both sequence norms, appended to the same-minute correlation. The control keeps the actual same-minute feature but rotates the volume sequence by 15 minutes only for the lag feature. Fit the fixed ridge logit adjustment on 2019 (8,760 hours) with train-only scaling, then score identical origins in 2020–2021 (17,520 hours); the reserve was not loaded.

| Variant | Balanced accuracy |
|---|---:|
| CUT | 55.308% |
| Same minute | 55.291% |
| Actual lag asymmetry | 55.149% |
| Rotated-volume lag | 55.218% |

The actual lag made 206 corrections and 237 new errors, giving -0.159 percentage points versus CUT (paired day-bootstrap 95% interval [-0.391,+0.078]). Same-minute and rotated controls also do not beat CUT. No evidence to promote the ordered lag. This is a fixed exploratory contrast, not a directional causal claim about how volume affects price. See run.py and metrics.json.
