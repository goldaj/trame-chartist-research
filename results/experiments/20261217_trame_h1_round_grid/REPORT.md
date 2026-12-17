# BTC H+1: round-price grid does not beat CUT

All five forecasts cover the same 17,520 Bitstamp H+1 origins in 2020–21. The transforms and four fitted models were fixed before scoring; fitting used 8,760 hours in 2019. The 2022–26 reserve was not read. No target, clock, or decision coverage changed.

| Configuration | Balanced accuracy | Corrections / new errors vs CUT |
|---|---:|---:|
| Original CUT | 55.308% | 0 / 0 |
| Logit recalibration only | 55.051% | 250 / 283 |
| True round-dollar grid | 55.122% | 246 / 267 |
| Quarter-grid shifted | 54.926% | 252 / 307 |
| Half-grid shifted | 55.012% | 242 / 282 |

True alignment beats the equally dense shifted witnesses and recalibration alone, but loses 0.186 percentage points to original CUT (paired calendar-day interval [-0.431,+0.088]). The loss occurs in both calendar years. This experiment provides no reason to replace CUT or to tune the grid phase on the same monitor. It is not a test of order-book clustering itself: the features use closed minute prices, not quotes or orders.

Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py INPUT_ROOT H1_BANK.npz` with the locked Bitstamp annual minute files and existing CUT bank (SHA-256 pinned in code). Aggregate output is in metrics.json; raw prices and per-origin predictions are not distributed. Version below records the actual local runtime.

Python 3.12.16; NumPy 2.3.5; pandas 2.2.3; scikit-learn 1.8.0.
