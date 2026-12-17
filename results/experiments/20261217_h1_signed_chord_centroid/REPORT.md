# BTC H+1 — signed centroid about the hourly path chord

On the exact same 17,520 monitor origins, CUT **55.308%**, area only **55.037%**, ordered centroid **55.070%**, time-symmetric centroid **55.148%**, permuted position **55.094%**. The intended adjustment repaired 561 errors and harmed 601 (1,162 changed decisions), with change −0.238 pp [−0.645,+0.125] by paired day bootstrap and both years down. Real order does not beat either position control. Do not retain.

Fixed recipe: the last complete hour is split into twelve fixed five-minute log returns, then cumulated. Subtract the endpoint-to-endpoint chord and divide by absolute five-minute variation. Compare signed average chord deviation only; add its signed centered temporal moment; compare a symmetric absolute-time moment or fixed permuted locations (seed 172344). CUT log-odds margin remains the offset. Fits use 8,760 TRAIN points in 2019, standardization fit on TRAIN only, logistic ridge 0.05, then monitor 2020–21. Bootstrap 1,000 whole UTC days, seed 172050.

Run `python run.py INPUT_ROOT FROZEN_H1_BANK.npz` (NumPy, pandas, SciPy, scikit-learn); the exact H1 bank hash and time grid are checked. Only pre-2022 yearly inputs and aggregate outputs. No 2022–26 reserve data used.
