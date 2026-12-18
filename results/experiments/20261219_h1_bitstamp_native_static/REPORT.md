# Native hourly OHLC recovers exact labels but does not improve CUT

[Protocol frozen](PROTOCOL.md) at `2eb6346ce2686684e67d475587d06be953604c1a`. Four date-bounded archives provide complete native hourly grids. After period boundaries and matching to the stale control, 1,293 August–September fit hours and 1,293 November–December DEV hours retain **2,586/2,586** exact native/frozen labels. A deliberately unfilled October and the first missing week in either block remove 336 otherwise eligible origins from this common support. Real model features end one hour before the prediction origin.

| DEV score | CUT | Native standalone | Native offset | One-week stale offset |
|---|---:|---:|---:|---:|
| November (550 h) | 55.581% | 49.027% | 51.744% | 52.585% |
| December (743 h) | 60.966% | 49.426% | 59.242% | 58.837% |
| Pooled (1,293 h) | 58.660% | 49.237% | 56.040% | 56.192% |

Native offset changes 283 predictions (126 repairs, 157 harms) and loses **2.619 points** to CUT; lower paired bound **−4.543 points**. It also underperforms the stale witness pooled. No promotion. December's existing CUT estimate is a month-specific development result, not a confirmed threshold. The successful source audit does not make the price features predictive or establish historical receipt.

Reproduce with four exact [Bitstamp native OHLC](https://www.bitstamp.net/api/#tag/Market-info/operation/GetOhlcData) month requests (step=3600, UTC bounds, limit equals hours in month, filenames YYYY-MM.json) and `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <native_dir> <hourly_bank.npz>`. [Aggregates and source digests](output.json) matched across two runs. Code SHA-256 `c92e7634b5628648de25d153024832dc7b64e3bde408643b7ffc2a711056f227`; aggregate `ce780ab7304305ed3477e57fe013da6ef7cafccb7b7d566569d5f3c6a24ae2cf`. No 2020/21 MONITOR scoring or 2022–26 reserve data.
