# BTC H+1: reentry into an earlier half-hour price range

First observed entry from outside into a half-hour price range from six hours before the completed input hour. Features use initial side, entry timing and departure side; 12-hour and price-reflected ranges are controls. All aligned to the same 17,520 monitor origins. Ridge fixed, trained only on 2019, monitor 2020/21 only.

CUT: 55.308% balanced accuracy. Six-hour range: 55.187% (−0.120 pp; UTC-day paired 95% interval −0.341 to +0.106; 174 repairs, 196 harms). Twelve-hour range: 55.261%; reflection: 55.145%. None is better than CUT pooled. No reserve access.

Reproduce with `python run.py PATH_TO_TRAME_RECOVERY PATH_TO_FROZEN_H1_NPZ`. No underlying prices are published.
