# BTC H+1: minute-open jump versus within-minute body

Split the change between consecutive closes into a jump from the previous close to the next open, then the open-to-close body. For consecutive positive-volume bars, use the signed jump mass and the opposite-body jump mass. Units are ratios of absolute combined movement, not prices. A rival rotates jumps 19 minutes within the same closed hour; another uses the total return instead of the gap. These are bar-derived proxies, not identified order-flow causes.

Same 8,760 TRAIN and 17,520 monitor origins as frozen CUT. Feature scales and a ridge-logistic adjustment are trained only on 2019. Monitor 2020/21 only; the 2022–26 reserve was not read. All 60 current-hour minutes have closed at the forecast cut. Paired 95% intervals resample complete UTC days.

| Variant | Balanced accuracy | Difference vs CUT | Repairs / harms |
|--|--:|--:|--:|
| CUT | 55.308% | 0 | 0 / 0 |
| Actual jump/body | 55.179% | -0.129 pp [-0.322, +0.061] | 118 / 138 |
| Rotated jumps | 55.129% | -0.179 pp [-0.365, -0.005] | 100 / 129 |
| Generic return/body | 54.629% | -0.679 pp [-0.952, -0.430] | 217 / 336 |

The actual feature lost in both years. It repaired only 4 of the 4,343 errors that all eight frozen decisions shared (3 in 2020 and 1 in 2021). Each of 2,000 label-blind random flip assignments matched on year, six-hour UTC phase, weekend, and CUT direction repaired at least as much balanced-accuracy weight; median 0.351 percentage points vs 0.022. This is diagnostic only: a random flip is not a forecast and can harm many correct calls. No evidence that this feature adds useful independent corrections.

Reproduce with `python run.py PATH_TO_TRAME_RECOVERY PATH_TO_FROZEN_H1_NPZ`. The script checks the frozen bank hash; only aggregate metrics are published.
