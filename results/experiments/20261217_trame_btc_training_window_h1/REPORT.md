# BTC H+1: more history did not improve this fixed predictor

All four models were scored on the same 17,540 complete hourly forecast targets in 2020–2021. The input is the sequence of closed Bitstamp bars built from minute candles; the target is strictly positive close-to-close return over the next hour (ties are nonpositive). This is a fixed logistic ablation, **not** a head-to-head comparison against CUT. Only training data set the scaling, coefficients and decision threshold. No 2022–2026 data were read.

| Training window | Rows | Balanced accuracy | Paired difference vs 2017–19, pp (weekly 95% interval) | Repairs / harms |
|---|---:|---:|---:|---:|
| 2017–2019 | 26,280 | 53.929% | reference | 0 / 0 |
| 2014–2016 | 26,194 | 53.796% | −0.133 [−0.582, +0.322] | 763 / 772 |
| 2012–2019, all eligible rows | 65,891 | 53.741% | −0.188 [−0.503, +0.132] | 393 / 418 |
| 2012–2019, evenly sampled | 26,280 | 53.921% | −0.008 [−0.355, +0.347] | 494 / 487 |

The largest training set uses 2.51× as many rows and is slightly worse in both monitor years. At equal training counts, broader time coverage is almost a tie overall, but goes in opposite directions in 2020 and 2021. Both intervals include zero. Held-monitor log loss is 0.687899 for recent training and 0.687963 for full-history training, also no improvement here. This does not show that old data are useless or that other grammars cannot benefit. It motivates testing a separately specified age-weighted fit or a regime-specific use of the older data, against this unweighted comparison, without reopening the reserve.

## Reproduction

Run `python run.py <directory-containing-input>` with NumPy, pandas and SciPy, using the normalized annual Bitstamp minute files named in the script. It drops incomplete hours and any feature/target row with missing or unusable input. Fixed seed 4114, 2,048 paired weekly-block draws. Exact metrics and yearly splits are in `metrics.json`. Raw market data are not included.
