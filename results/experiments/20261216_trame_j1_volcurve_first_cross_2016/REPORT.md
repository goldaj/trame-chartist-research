# 2016 J+1 volatility pulse: the initial gain did not replicate

The locked VIX/VIX3M first-crossing rule activated five times on 366 BTC J+1 targets in 2016 and changed just two decisions. **One repair, one harm**, with **48.223% balanced accuracy** vs **48.141%** for the same rebuilt TWIN-additive reference (+0.082 percentage point). **1,885/2,048** calendar-matched placebos equalled or beat this small gain; the placebo median was the observed gain and its 95th percentile was +0.641 point.

| Full 2016 calendar | Balanced accuracy | Corrections / harms |
|---|---:|---:|
| Rebuilt TWIN-additive | 48.141% | 0 / 0 |
| First-crossing pulse | 48.223% | 1 / 1 |
| Two-session delay | 47.903% | 1 / 2 |
| Persistent curve direction | 49.423% | 77 / 55 |

TWIN plus fresh pulse peaks at **48.462% even with answers**. The first-crossing rule misses the frozen support and placebo hurdles. This is too sparse to confirm or refute a general economic relationship; do not retain the current pulse as a validated BTC directional rule. The persistent-level witness did better in this early window but was worse than TWIN in [the locked 2017–21 discovery](../20261216_trame_j1_volcurve_first_cross/REPORT.md); it was not a candidate for promotion here.

[Protocol](PROTOCOL.md) 94c38fc8416314a30a24c1f5062ad9ddeea85075. Trained the unchanged TWIN-additive recipe on 1,053 2013–15 targets, 20-day embargo, minute-derived exact 60-minute and 24-hour buckets. Retained all 366 forecast targets in 2016, of which 253 carried an eligible two-day-delayed joined session. 2016 is disjoint from the discovery window, but not a pristine reserve across other TRAME work. The original source closes do not provide actual receipt times. No selection, no 2022–26 reserve, no public price or per-case records. Python 3.12.16, NumPy 2.3.5, pandas 2.2.3; two byte-identical [aggregate runs](metrics.json), [code](run.py). Run `OPENBLAS_NUM_THREADS=1 python run.py /path/to/authorized/archive-and-original-research`.