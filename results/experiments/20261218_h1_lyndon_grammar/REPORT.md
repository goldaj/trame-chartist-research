# BTC H+1: causal Lyndon grammar does not improve the reference

**Decision: do not promote.** The factorization of ordered two-minute signs modestly outscored the count-and-move control in aggregate but not in both years, lost to its shuffled-word control, and underperformed CUT.

| Arm | Balanced accuracy | 2020 | 2021 | Fixes / regressions vs CUT |
| --- | ---: | ---: | ---: | ---: |
| CUT | 55.308% | 56.830% | 53.807% | 0 / 0 |
| Count and move | 54.941% | 56.622% | 53.278% | 151 / 223 |
| Original Lyndon order | 54.994% | 56.558% | 53.449% | 190 / 253 |
| Reversed order | 54.897% | 56.331% | 53.483% | 215 / 295 |
| Shuffled order | 55.042% | 56.765% | 53.337% | 246 / 301 |

Original lift vs CUT: −0.314 percentage point, paired day-block 95% interval [−0.546, −0.079]. The lift vs count and move is +0.053 point [−0.120, +0.239]; the weak lift does not isolate a contribution from chronology. The shuffle deliberately preserves counts, not runs; with finite training it is one frozen placebo, not a randomization p-value.

[Protocol](PROTOCOL.md) was fixed at commit `6bd899d4388190e5935e387714b4eeda260376bf`. [Runner](run.py) at `6f35459b26a11ac23a4499933dacdad924bbe0ff` and [aggregate outputs](metrics.json) provide replay. Use `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <pre-2022 corpus directory> <frozen CUT bank>`. On Python 3.12 with NumPy 2.3.5, 26,277 train and 17,520 monitor origins qualified; all monitor labels matched the two independently reconstructed closes. The experiment used 2017–21 Bitstamp files only. No holdout access, no predictions were promoted.
