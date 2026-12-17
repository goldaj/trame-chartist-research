# USD/JPY session separation for BTC J+1

New hypothesis: the FX move in Tokyo and New York captures different
trading regimes; a session contrast may be more informative than a single
hour. Lock the same existing 2017–2021 HistData FX extract used at H+1.
At each BTC midnight prediction origin use the preceding UTC day's Tokyo
09:00–15:00 JST and New York 09:00–15:00 local (DST explicitly resolved).
Both windows must have all six consecutive bars, and must have closed
at least one hour before the origin. No weekend carry, no proxy for absent
bars, no use of post-2021 data. Sum quantized within-bar moves (not an exact
close-to-close return, because gaps are omitted).

Use three one-parameter logistic offsets to frozen TWIN: signed average
of the two session sums, signed New York minus Tokyo, and absolute average
as the direction-free control. Fit and standardize on 2017–2019 only.
Report common-date balanced accuracy, full panel if inactive means TWIN,
paired weekly block interval and per-year signs on 2020/21. No test-period
feature or cutoff selection. Require common support, both years positive
and the pooled lower confidence bound positive before retaining.
