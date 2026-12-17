#!/usr/bin/env python3
"""Test reversal-odd path features against clock rotation and fixed-fit reversal."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
D=86400
def utc(year): return int(pd.Timestamp(year=year,month=1,day=1,tz="UTC").timestamp())
def logit(p):
    p=np.clip(p,1e-8,1-1e-8); return np.log(p/(1-p))
def ba(y,r): return sum(r[y==i].mean() for i in (0,1))/2
def ci90(y,x,w):
    n=len(y);r=[];rng=np.random.default_rng(2026121704)
    for _ in range(2000):
        i=(rng.integers(0,n,int(np.ceil(n/w)))[:,None]+np.arange(w)).ravel()[:n]%n
        yt=y[i]
        if yt.any() and not yt.all():r.append(ba(yt,x[i]))
    return list(np.quantile(r,[.05,.95]))
def load_minutes(folder):
    arr=[]; hashes={}
    for year in range(2016,2022):
        p=folder/f"BTCUSD_bitstamp_1min_{year}.csv.gz"
        a=pd.read_csv(p,usecols=["datetime_utc","open","close"])
        t=pd.to_datetime(a["datetime_utc"],utc=True).astype('int64').to_numpy()//10**9
        assert t.min()>=utc(year) and t.max()<utc(year+1)
        arr.append((t,a.open.to_numpy(),a.close.to_numpy()))
        hashes[str(year)] = hashlib.sha256(p.read_bytes()).hexdigest()
    t,o,c=(np.concatenate([x[i] for x in arr]) for i in range(3))
    assert np.all(t%60==0) and np.all(np.diff(t)>0)
    return t,o,c,hashes
def feat(t,o,c,k,g):
    period=k*60; h=t//period
    dates,first,num=np.unique(h,return_index=True,return_counts=True)
    full=(num==k) & (t[first]==dates*period)
    dates=dates[full]; ix=first[full,None]+np.arange(k)
    valid=(o[ix[:,0]]>0) & np.isfinite(o[ix[:,0]]) & ((c[ix]>0)&np.isfinite(c[ix])).all(1)
    dates=dates[valid];ix=ix[valid]
    r=np.diff(np.column_stack([np.log(o[ix[:,0]]),np.log(c[ix])]),axis=1)
    sq=(r*r).sum(1);den=np.where(sq>0,sq,1)
    bag=np.column_stack([r.sum(1)/np.sqrt(den),np.log(np.maximum(sq,1e-16)),np.sign(r).mean(1)])
    w=(np.arange(k)-(k-1)/2)/np.sqrt((k*k-1)/12)
    def odd(r):
        first=r[:,:k//4].sum(1)
        last=r[:,-k//4:].sum(1)
        return np.column_stack([(r*w).sum(1)/np.sqrt(den),
              (r*r*w).sum(1)/den,(last-first)/np.sqrt(den)])
    rng=np.random.default_rng(2026121706+k)
    offset=rng.integers(0,k,size=len(r))
    rot=r[np.arange(len(r))[:,None],(np.arange(k)+offset[:,None])%k]
    actual=odd(r)
    assert np.allclose(odd(r[:,::-1]),-actual,rtol=0,atol=1e-12)
    assert np.allclose(rot.sum(1),r.sum(1),rtol=0,atol=1e-14)
    return (dates+1)*period,np.column_stack([bag,actual,odd(rot)])
def test(bank,key,step,dates,f):
    with np.load(bank,allow_pickle=False) as a:
        t=a["t"];y=a["y"];p=a[key];pr=a["prior"]
    assert t.max()<utc(2022)
    origin=t-step
    ix=np.clip(np.searchsorted(dates,origin),0,len(dates)-1)
    keep=(dates[ix]==origin)
    fit=keep&(t>=utc(2017))&(t<utc(2020))
    test=keep&(t>=utc(2020))
    v=f[ix]
    ref=p>pr
    confidence=(logit(p)-logit(pr))[:,None]
    threshold=float(y[fit].mean())
    result={"fit_rows":int(fit.sum()),"fit_prior":threshold,"slices":{}}
    models={"reference_refit":confidence,"bag":np.column_stack([confidence,v[:,:3]]),
            "actual":np.column_stack([confidence,v[:,:6]]),
            "rotated":np.column_stack([confidence,v[:,:3],v[:,6:]])}
    pmap={}
    for k,x in models.items():
        m=make_pipeline(StandardScaler(),LogisticRegression(C=1,max_iter=2000))
        m.fit(x[fit],y[fit]);output=ref.copy();output[test]=m.predict_proba(x[test])[:,1]>threshold
        pmap[k]=output
        if k=="actual":
            rev=x[test].copy(); rev[:,-3:]*=-1
            reverse=ref.copy();reverse[test]=m.predict_proba(rev)[:,1]>threshold
            pmap["reversed_fixed_fit"]=reverse
    for lab,lo,hi in (("2020",2020,2021),("2021",2021,2022),("pool",2020,2022)):
        scope=(t>=utc(lo))&(t<utc(hi));use=scope & keep
        yt=y[use];base=ref[use]==yt
        row={"n":len(yt),"all_n":int(scope.sum()),"reference":ba(yt,base)}
        for k,b in pmap.items():
            d=(b[use]==yt).astype(int)-base.astype(int)
            row[k]={"score":ba(yt,b[use]==yt),"lift":ba(yt,d),"switches":int((d!=0).sum()),
                    "repairs":int((d==1).sum()),"harms":int((d==-1).sum())}
            if lab=="pool":row[k]["interval90"]=ci90(yt,d,7*D//step)
        for k in ("bag","rotated","reversed_fixed_fit"):
            d=(pmap["actual"][use]==yt).astype(int)-(pmap[k][use]==yt).astype(int)
            row["actual_vs_"+k]={"lift":ba(yt,d)}
            if lab=="pool":row["actual_vs_"+k]["interval90"]=ci90(yt,d,7*D//step)
        result["slices"][lab]=row
    return result
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("minutes","h1","d1"):p.add_argument("--"+k,type=Path,required=True)
    a=p.parse_args(); t,o,c,sha=load_minutes(a.minutes)
    print(json.dumps({"input_sha256":sha,
       "H+1":test(a.h1,"cut",3600,*feat(t,o,c,60,5)),
       "J+1":test(a.d1,"additive",D,*feat(t,o,c,1440,15))},indent=2))
