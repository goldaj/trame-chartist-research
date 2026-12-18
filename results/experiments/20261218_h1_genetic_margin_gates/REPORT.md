# H+1 BTC: genetic search for bounded disagreement gates

Prespecified like-for-like search in one 7×4×4×7 discrete space. A gene decides whether to depart from CUT for one of seven actual frozen prediction models, and only on a disagreement. Gene fields: model choice; one of four upper quantiles of CUT absolute logit margin; one of four lower quantiles of the specialist's confidence advantage; and an origin-time gate (all, one of four UTC quarters at target close, weekday, weekend). Percentile cutoffs are computed only from 2019 TRAIN features. No constant-direction vote or future candle. Preserve CUT whenever the rule does not fire, so this is not selective accuracy/abstention.

Six fixed seeds per search. Both search arms evaluate exactly 192 unique genes per seed. The genetic arm mostly mutates one typed field of a top-12 parent (with uniform exploration and fallback); the comparison samples uniformly without replacement. Optimize worst paired balanced-accuracy change across three chronological 2019 nonoverlapping blocks, then average paired change, then fewer activations; at least 12 TRAIN changes enforced. All choices fixed before scoring the 17,520 2020–21 monitor hours. No opened reserve. Paired 750 calendar-day block intervals per selected row, recorded in metrics, not used to select.

| Search | Median selected score on MONITOR | Min–max across frozen seeds | Won against CUT |
|---|---:|---:|---:|
| Genetic | 55.109% | 55.099–55.166% | 0 / 6 |
| Same-budget random | 55.099% | 55.093–55.281% | 0 / 6 |
| Locked CUT | 55.308% | — | reference |

Genetic search found a positive worst-TRAIN-block gain of 0.087–0.111 percentage points in each seed; gains did not transport. For example, its two highest MONITOR results changed 836 decisions each, fixing 404 and spoiling 432. The better-looking random seed changed only 35 decisions, fixing 15 and spoiling 20. The relevant conclusion is no improvement for either search in this space, not that genetic optimization can never help. No seed or gene is promoted.

Reproduce with OPENBLAS_NUM_THREADS=1 python run.py <frozen-hourly-bank.npz>. Bank checksum pinned, no raw predictions included.
