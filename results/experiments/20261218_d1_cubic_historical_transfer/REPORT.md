# BTC J+1: historical transport check for the signed triplet grammar

The later TWIN-relative result was exploratory and concentrated in 2020. Here, fit a simple OHLC-close-derived price reference and the triplet adjustment on 2014–16, then score both on 730 common 2017–18 origins. This is a different baseline and an earlier era, not an independent prospective replication or a retest on the later TWIN bank. Earliest read is 2013 for lagged windows; no 2019+ data are read in this run.

The simple reference uses recent one-, three- and seven-bar price-shape summaries (six signed changes across seven past completed closes), plus recent absolute change and sign averages. The ordered and permuted adjustments each add normalized daily net and the prior triplet test as standalone and baseline-interaction terms. Scales and fits use TRAIN only; the fixed permutation is seeded exactly as in the original triplet experiment. Use the first available UTC midnight outcome after the forecast, with inputs through the prior completed day.

| Feature | Balanced accuracy | Paired lift vs early reference, pp | Repairs / harms |
|--|--:|--:|--:|
| Early price-only reference | 49.121% | 0 | 0 / 0 |
| Ordered triplets | 49.775% | +0.654 (-2.704 to +3.875) | 76 / 71 |
| Permuted triplets | 50.729% | +1.608 (-1.563 to +4.803) | 68 / 56 |
| Normalized daily net only | 50.099% | +0.978 (-0.678 to +2.512) | 25 / 18 |

None of the changes is established in the paired weekly bootstrap. The ordered triplets were worse than baseline in 2017 and better in 2018, but lost to the permuted control overall. This does not support transporting the ordering interpretation to the earlier era. No evidence of 60%.

Run `python run.py PATH_TO_TRAME_RECOVERY`. Inputs are listed in `inputs.sha256`. TRAIN: 1,096 days. Monitor: 730 days. No timestamp windows dropped.
