# Equal-volume bars did not beat CUT

Changing the segmentation from equal elapsed time to equal observed volume slightly improved the matched gate, but did not improve next-hour direction over unchanged CUT on 17,514 matched hours in 2020–21.

| Gate | Balanced accuracy | Repairs / harms vs CUT |
|---|---:|---:|
| Unchanged CUT | 55.310% | 0 / 0 |
| Margins only | 55.222% | 159 / 167 |
| Four equal-time bins | 55.084% | 224 / 253 |
| Four equal-volume bins | 55.136% | 196 / 217 |

Equal-volume vs. equal-time: +0.052 points, 95% paired week interval −0.121 to +0.213. Equal-volume loses against CUT in both years (−0.248 and −0.100 points), pooled −0.174 points. Not an improvement to retain or validate. The 24-hour volume bins assume uniform within-hour accrual and are only an approximate volume clock, so this test does not rule out execution-level event bars.

The export label is a close timestamp and the CSV timestamp labels a bar open; the code verifies every eligible nonflat direction against the correct closure pair. Only bars closed before the issue contribute features. TRAIN: 26,234 origins from 2017–19. No review of reserve rows, no trading, no PnL. [Preregistration](PREREG.md) · [Code](pilot.py) · [Metrics](metrics.json).
