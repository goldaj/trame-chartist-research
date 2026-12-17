"""Audit volume-zero Bitcoin candles in frozen pre-reserve inputs; no labels."""
from pathlib import Path
import json
import sys
import numpy as np
import pandas as pd

root = Path(sys.argv[1])
rows = {}
for year in range(2018, 2022):
    f = root / 'input' / f'BTCUSD_bitstamp_1min_{year}.csv.gz'
    d = pd.read_csv(f, usecols=['datetime_utc','open','high','low','close','volume'])
    t = pd.to_datetime(d.pop('datetime_utc'), utc=True).astype('int64').to_numpy() // 10**9
    start, stop = (int(np.datetime64(f'{r}-01-01','s').astype(int)) for r in (year,year+1))
    assert start<=t[0]<=t[-1]<stop and np.all(t%60==0) and np.all(np.diff(t)>0)
    z = d.volume.to_numpy()==0
    close = d.close.to_numpy()
    diffuse = np.ptp(d[['open','high','low','close']].to_numpy(),axis=1)>0
    changed = np.r_[False, (close[1:]!=close[:-1]) & (np.diff(t)==60)]
    # Longest adjacent zero-volume run; do not extend a run across a timestamp gap.
    starts = np.flatnonzero(z & np.r_[True, (~z[:-1]) | (np.diff(t)!=60)])
    ends = np.flatnonzero(z & np.r_[(~z[1:]) | (np.diff(t)!=60), True])
    assert len(starts)==len(ends) and np.all(ends>=starts)
    rows[year] = dict(minutes=len(t), missing=int((stop-start)//60-len(t)),
        zero_volume=int(z.sum()), zero_nonflat=int((z&diffuse).sum()),
        zero_close_changed=int((z&changed).sum()), positive_flat=int(((~z)&(~diffuse)).sum()),
        longest_zero_run=int(np.max(ends-starts+1,initial=0)))
print(json.dumps(rows,indent=2))
