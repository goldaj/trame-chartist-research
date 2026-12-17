# BTC J+1: realised jump fraction does not beat TWIN

[Barndorff-Nielsen and Shephard (2004)](https://academic.oup.com/jfec/article-abstract/2/1/1/960705) motivate a difference between realised variance and bipower variation under an idealized price process. Here the clipped difference is only an empirical relative jump proxy; no individual jump is statistically classified.

| Input | Balanced accuracy |
|---|---:|
| Original TWIN | 56.317% |
| Recalibration alone | 52.541% |
| Recalibration + realised variance | 52.517% |
| True ordered jump fraction | 53.920% |
| Same-day fixed-permutation witness | 52.841% |

All five forecasts use the same 731 monitor days. The ordered term beats the model-based controls but not the original TWIN: −2.397 points, paired weekly interval [−5.002,+0.398], both annual changes negative, with 66 repairs and 72 harms. The result does not justify retaining this variant. The feature ends at the target origin, fitting uses only 365 2019 rows, and neither the target labels nor the 2022–26 reserve changed. Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py INPUT_ROOT DAILY_BANK.npz` on the locked data described in the protocol.
