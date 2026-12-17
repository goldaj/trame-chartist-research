#!/usr/bin/env python3
"""Frozen event-window Treasury auction demand diagnostic."""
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
EXCLUDE={('2019-06-21','9128286T2'),('2019-11-05','912828TY6')}
def features(path):
    x=pd.DataFrame(json.loads(path.read_text())["data"])
    assert ((x.security_type=="Note") & (x.inflation_index_security=="No") & (x.original_security_term=="10-Year")).all()
    audit=list(zip(x.auction_date,x.cusip))
    assert EXCLUDE<=set(audit)
    x=x.loc[[k not in EXCLUDE for k in audit]].copy()
    x["date"]=pd.to_datetime(x.auction_date,utc=True)
    x=x.sort_values("date")
    assert x.date.is_unique and x.pdf_filenm_comp_results.str.startswith("R_").all()
    x["cover"]=np.log(x.bid_to_cover_ratio.astype(float))
    x["dealer"]=-x.primary_dealer_accepted.astype(float)/x.comp_accepted.astype(float)
    cols=["cover","dealer"]
    surprise=x[cols]-x.groupby("reopening")[cols].transform(lambda z:z.shift(1).rolling(6).median())
    f=np.column_stack([surprise, surprise.shift(1)])
    return x,f
def blocks(y,d,ids):
    rng=np.random.default_rng(2026121703)
    groups=[np.flatnonzero(ids==i) for i in np.unique(ids)]; b=[]
    for _ in range(2000):
        idx=np.concatenate([groups[j] for j in rng.integers(len(groups),size=len(groups))])
        yt=y[idx]
        if yt.any() and not yt.all():b.append(ba(yt,d[idx]))
    return list(np.quantile(b,[.05,.95]))
def replay(path,name,step,x,f):
    with np.load(path,allow_pickle=False) as a:
        t=a["t"];y=a["y"];p=a[name];prior=a["prior"]
    assert t.max()<utc(2022)
    origin=t-step
    release=x.date.astype("int64").to_numpy()//10**9+2*D
    ix=np.maximum(0,np.searchsorted(release,origin,side="right")-1)
    event=(origin>=release[ix])&(origin-release[ix]<2*D)&np.isfinite(f[ix]).all(1)
    fit=event & (t>=utc(2017)) & (t<utc(2020))
    test=event & (t>=utc(2020))
    threshold=float(y[fit].mean())
    b=p>prior
    base=(logit(p)-logit(prior))[:,None]
    pred={}
    for l,z in (("refit",base),("demand",np.column_stack([base,f[ix,:2]])),
                ("stale",np.column_stack([base,f[ix,2:]]))):
        mdl=make_pipeline(StandardScaler(),LogisticRegression(C=1,max_iter=2000))
        mdl.fit(z[fit],y[fit])
        arr=b.copy();arr[test]=mdl.predict_proba(z[test])[:,1]>threshold
        pred[l]=arr
    ans={"fit_rows":int(fit.sum()),"fit_events":len(np.unique(ix[fit])),"fit_up_fraction":threshold,"slices":{}}
    for l,lo,hi in (("2020",2020,2021),("2021",2021,2022),("pool",2020,2022)):
        scope=(t>=utc(lo)) & (t<utc(hi))
        use=scope & event
        yt=y[use];orig=b[use]==yt
        row={"event_rows":int(use.sum()),"events":len(np.unique(ix[use])),
             "reference":ba(yt,orig),"all_rows":int(scope.sum()),"all_reference":ba(y[scope],b[scope]==y[scope])}
        for k,a in pred.items():
            hit=a[use]==yt;d=hit.astype(int)-orig.astype(int)
            result={"score":ba(yt,hit),"lift":ba(yt,d),"switches":int((d!=0).sum()),
                    "repairs":int((d==1).sum()),"harms":int((d==-1).sum()),"all_score":ba(y[scope],a[scope]==y[scope])}
            if l=="pool":result["interval90"]=blocks(yt,d,ix[use])
            row[k]=result
        diff=(pred["demand"][use]==yt).astype(int)-(pred["refit"][use]==yt).astype(int)
        row["demand_vs_refit"]={"lift":ba(yt,diff),"changed":int((diff!=0).sum()),"repairs":int((diff==1).sum()),"harms":int((diff==-1).sum())}
        if l=="pool":row["demand_vs_refit"]["interval90"]=blocks(yt,diff,ix[use])
        ans["slices"][l]=row
    return ans
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("auction","h1","d1"):p.add_argument("--"+k,type=Path,required=True)
    a=p.parse_args();x,f=features(a.auction)
    print(json.dumps({"source":{"sha256":hashlib.sha256(a.auction.read_bytes()).hexdigest(),"nominal_auctions":len(x),
                    "first":str(x.date.min()),"last":str(x.date.max()),"annual":x.groupby(x.date.dt.year).size().to_dict()},
                     "H+1":replay(a.h1,"cut",3600,x,f),"J+1":replay(a.d1,"additive",D,x,f)},indent=2))
