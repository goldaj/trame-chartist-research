# BTC J+1: funding-rate dispersion did not beat TWIN

Fixed exploratory crossover: 366 TRAIN days in 2020, all 365 original 2021 monitoring origins, and the same TWIN anchor. Reserve not loaded. Fit an additive logit offset to the frozen TWIN score-minus-prior; standardisation and one ridge fit (0.05, no selection) on TRAIN only. For each publication, use the midrank against the 20 previous admitted records and the score interaction. Mask both versions to complete cases; subtract BGCR from SOFR for both P99−P1 width and volume-weighted median. Availability-only and seven-day stale tail probes test alternative explanations. The availability control has constant monitor activation, but variable train activation; it is not itself a predictive source.

Historical clock approximation: 15:00 America/New_York on the next shared business day in the official effective-date calendar, after the possible same-day revision window; retain latest released record for no more than five days, compare to origin t−86400. The [Fed documentation](https://www.newyorkfed.org/markets/reference-rates/additional-information-about-reference-rates) supports next-business-day publication and possible afternoon correction, but a historical download is not an authenticated first print. One nonnumeric tail record is removed before taking rolling ranks, and the final record does not have a known publication within the archive. No raw publisher data is shipped.

| Rule | Balanced accuracy | Paired delta (pp) | Repairs/harms |
|---|---:|---:|---:|
| Original TWIN | 55.698% | 0 | 0/0 |
| Availability only | 55.444% | −0.254 | 1/2 |
| Tail width | 53.532% | −2.166 | 16/24 |
| Median spread | 53.866% | −1.831 | 3/10 |
| Delayed tail | 54.415% | −1.283 | 37/42 |

Tail-width 95% paired weekly bootstrap interval: −5.187 to +0.598 points (1,000 draws, seed 172009); both calendar halves below TWIN. Changing dispersion despite equal medians did not yield reliable out-of-sample corrections. Retain neither signal; 60% not reached. Source audit remains valid as a description of the archive, not evidence of forecasting usefulness.
