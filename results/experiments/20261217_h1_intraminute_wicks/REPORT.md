# BTC H+1 — upper versus lower intraminute wicks

At identical 17,520 2020–21 monitored hours: CUT **55.308%**, candle bodies alone **55.252%**, range-weighted wick **55.214%**, equal-minute wick **55.227%**, half-sign contrast **55.200%**. The intended weighted wick repairs 146 errors and harms 166 on 312 changes, giving −0.094 pp [−0.291,+0.114] compared with CUT, both years down. The price-body-only witness did better. Do not retain.

Within the last fully closed hour, each minute contributes lower-minus-upper wick, computed from open/close versus low/high. Normalize either by the sum of all minute ranges (range-weighted) or normalize individually before averaging over nonzero ranges. A half-sign contrast subtracts contributions in the last half instead of pooling the two. All use the frozen CUT logit margin and the normalized sum of candle bodies; train-only standardization and logistic ridge 0.05 on 8,760 hours in 2019. Paired 1,000-draw whole-day bootstrap, seed 172050. This adds intrabar range geometry but cannot resolve order within a minute.

Reproduce with `python run.py INPUT_ROOT FROZEN_H1_BANK.npz`; the bank hash, time grid and price invariants are checked. Inputs use yearly Bitstamp files through 2021 only. No reserve data or raw price outputs.
