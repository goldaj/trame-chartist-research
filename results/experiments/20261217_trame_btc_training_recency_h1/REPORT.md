# BTC H+1: recency weighting did not close the gap to CUT

On the exact same 17,520 hourly targets in 2020–2021, CUT scored **55.308%** balanced accuracy. The three prespecified exponential half-lives (six months, one year, two years) all fell short. Target labels matched CUT at every joined timestamp.

| Fixed fit | Training rows | Effective weighted rows | Balanced accuracy | Paired change vs recent, pp [95% interval] | Change vs CUT, pp [95% interval] |
|---|---:|---:|---:|---:|---:|
| Recent 2017–19 | 26,280 | 26,280 | 53.916% | reference | −1.392 [−2.030, −0.762] |
| All 2012–19, equal weights | 65,891 | 65,891 | 53.728% | −0.188 [−0.503, +0.132] | −1.580 [−2.185, −0.958] |
| 6-month half-life | 65,891 | 12,645 | 54.206% | +0.290 [−0.058, +0.630] | −1.102 [−1.725, −0.477] |
| 1-year half-life | 65,891 | 24,997 | 53.962% | +0.047 [−0.250, +0.345] | −1.346 [−1.954, −0.730] |
| 2-year half-life | 65,891 | 43,537 | 53.815% | −0.100 [−0.357, +0.181] | −1.492 [−2.097, −0.884] |

The six-month model was slightly better than the recent logistic comparator in both years (+0.239 and +0.349 points), but its paired interval crosses zero, it worsens log loss (0.688615 vs 0.687947) and against CUT it introduced 1,579 errors for 1,381 repairs. The data do not establish that the ancient observations are responsible for the increase: the six-month model puts most effective weight near the end of training. On this representation it is not worth searching additional half-lives on the same monitor. A separate, preregistered comparison with short equal-weight training would be needed to isolate any contribution from truly old observations.

Protocol and script frozen in c4fc4f937d51858b1349de86eacfbb72232421ce before execution. Reproduce with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <directory-containing-input> <frozen-CUT-npz>`. The script reads only annual minute files through 2021 and checks the frozen pre-2022 bank digest. Raw data and predictions are not distributed. Fixed 2,048 paired weekly resamples. No confirmatory reserve opened.
