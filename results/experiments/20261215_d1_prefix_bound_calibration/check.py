import sys,hashlib
from pathlib import Path
import numpy as np,pandas as pd
old=Path(sys.argv[1]);s=old.read_bytes()
assert hashlib.sha256(s).hexdigest()=="77bcf99519782d9a0dce917e2e91e52410070f21ac4fc0b15afbd77929b0a6a9"
head=s.decode()
t=head[head.index('TH=np.quantile'):].replace('for k in (6,8,10):','for k in (12,18,22):').replace('(12-k)','(24-k)')
def blocks(yr):
    p=Path(sys.argv[2])/f"BTCUSD_bitstamp_1min_{yr}.csv.gz"
    pins[yr]=hashlib.sha256(p.read_bytes()).hexdigest()
    d=pd.read_csv(p,usecols=['datetime_utc','open','close'])
    x=pd.to_datetime(d.datetime_utc,utc=True).to_numpy(dtype='datetime64[s]').astype('int64')
    assert np.all(x%60==0) and np.all(np.diff(x)>0)
    assert np.all(x.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr)
    e=np.r_[0,np.flatnonzero(np.diff(x//3600))+1,len(x)]
    y=e[:-1];z=e[1:];m=(z-y==60)&(x[y]%3600==0)&(x[z-1]==x[y]+3540)
    h=x[y[m]]
    a=np.log(d.close.to_numpy()[z[m]-1]/d.open.to_numpy()[y[m]])
    g=dict(zip(h,a))
    R=[range(int(i),int(i)+86400,3600) for i in h if i%86400==0]
    A=np.asarray([[g[j] for j in rr] for rr in R if all(j in g for j in rr)])
    assert A.shape[1]==24 and np.isfinite(A).all()
    return A
pins={};U=np.vstack([blocks(yr) for yr in (2017,2018,2019)])
import json
exec(compile(t,str(old),'exec'))
