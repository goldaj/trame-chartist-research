"""Diagnostic only; does not change direction labels or use the reserve."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
import pandas as pd
root=Path(sys.argv[1])
def at(y): return np.datetime64(f'{y}-01-01','s').astype('int64')
def parse():
    annual=[]
    for year in range(2016,2022):
        p=root/'input'/f'BTCUSD_bitstamp_1min_{year}.csv.gz'
        g=pd.read_csv(p,usecols=['datetime_utc','close'])
        g['t']=pd.to_datetime(g.pop('datetime_utc'),utc=True).astype('int64')//10**9
        assert (g['t'].diff().iloc[1:]>0).all() and (g['t']%60==0).all()
        assert g['t'].min()>=at(year) and g['t'].max()<at(year+1)
        assert np.isfinite(g).all().all() and (g.close>0).all()
        annual.append(g)
    return pd.concat(annual,ignore_index=True)
def bank(sub, step):
    p=root/sub/'private_predictions.npz'; z=np.load(p)
    if step==3600:
        assert hashlib.sha256(p.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
    else:
        h=hashlib.sha256()
        for k in z.files:h.update(k.encode());h.update(z[k].tobytes())
        assert h.hexdigest()=='9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0'
    return z
def run(g,sub,key,step):
    a=g.groupby(g['t']//step*step).agg(close=('close','last'),n=('t','size'))
    a=a[a.n==step//60].close
    z=bank(sub,step);t=z['t'];assert t.min()>=at(2017) and t.max()<at(2022)
    ok=np.logical_and.reduce([np.isin(t-j*step,a.index) for j in [1,2,3]])
    t=t[ok]; y=z['y'][ok].astype(bool)
    old=z[key][ok]>z['prior'][ok]
    C2,C1,C0=[a.loc[t-j*step].to_numpy() for j in [3,2,1]]
    future=np.log(C0/C1); previous=np.log(C1/C2)
    bad=(future>0)!=y
    out=dict(eligible=int(ok.sum()),original=int(len(ok)),mismatches=int(bad.sum()),mismatch_rate=float(bad.mean()),
             mismatch_at_zero=int((bad&(future==0)).sum()))
    if bad.mean()>.01:
        out['diagnostic']='skipped: label discrepancy above preregistered 1% threshold'
        return out
    tr=t<at(2020); te=~tr
    def describe(m,period):
        yd=y&m; ny=(~y)&m
        return dict(n=int(m.sum()),up=int(yd.sum()),down=int(ny.sum()),
            errors=int((m&(old!=y)).sum()),
            error_share=float((m&(old!=y)).sum()/(period&(old!=y)).sum()),
            bacc=float(50*(old[yd].mean()+(~old[ny]).mean())) if yd.any() and ny.any() else None)
    periods=[te,(t>=at(2020))&(t<at(2021)),t>=at(2021)]
    out['reference']=[describe(m,m) for m in periods]
    for name,r in [('realized_future',future),('known_past',previous)]:
        q=np.quantile(np.abs(r[tr]),[.2,.4,.6,.8]); b=np.searchsorted(q,np.abs(r),side='right')
        out[name]=dict(cutoffs_bps=(10000*q).tolist(),bands=[[describe((b==i)&m,m) for i in range(5)] for m in periods])
    return out
if __name__=='__main__':
    g=parse()
    print(json.dumps(dict(H1=run(g,'exotic115','cut',3600),J1=run(g,'daily39','additive',86400)),indent=2))
