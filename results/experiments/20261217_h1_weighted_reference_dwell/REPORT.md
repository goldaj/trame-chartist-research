# H+1 price dwell around a weighted reference

Take the last fully closed hour. Describe how much of that window price spent above versus below a reference, and its finishing displacement relative to the hourly range. The aligned reference is the volume-weighted mean of minute log closes (a proxy, not executed-trade VWAP). Two controls use equal weights or rotate the observed minute-volume sequence by 19 places. The reference is computed only once the hourly window is closed in every arm. Use the same train-only scaler and fixed residual logistic fit and the same 17,520 2020–21 origins. The reserve was not loaded.

| Variant | Balanced accuracy |
|---|---:|
| CUT | 55.308% |
| Equal-weight reference | 54.908% |
| Actual volume-weighted reference | 54.959% |
| Rotated volumes | 54.847% |

The aligned version corrected 345 errors while spoiling 409 correct CUT decisions. Its -0.349 percentage point change has a paired day-bootstrap 95% interval [-0.662,-0.065] pp. Both annual differences are negative. Volume positioning modestly improves on the two dwell controls here but does not support promoting this token. No trading or future price inference is asserted from this exploratory monitor.
