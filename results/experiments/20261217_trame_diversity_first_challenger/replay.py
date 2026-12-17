#!/usr/bin/env python3
"""Replay one unlabeled diversity-first challenger and a matched action witness."""
from pathlib import Path
import argparse, hashlib, json
from datetime import datetime, timezone
import numpy as np
def utc(y): return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def ba(y,r): return sum(r[y==i].mean() for i in (0,1))/2
def bootstrap(y,d,w):
    n=len(y); rep=[]; rng=np.random.default_rng(2026121701)
    for _ in range(2000):
        i=(rng.integers(0,n,int(np.ceil(n/w)))[:,None]+np.arange(w)).ravel()[:n]%n
        yt=y[i]
        if yt.any() and not yt.all(): rep.append(ba(yt,d[i]))
    return list(np.quantile(rep,[.05,.95]))
def matched(y,b,eligible,chosen,t):
    month=t.astype("datetime64[s]").astype("datetime64[M]")
    m=month.astype(int)*2+b.astype(int)
    wt=np.where(y,.5/y.sum(),.5/(~y).sum())*np.where(b!=y,1,-1)
    groups=[]
    for lab in np.unique(m):
        idx=np.flatnonzero((m==lab)&eligible)
        k=int(((m==lab)&chosen).sum())
        if k:
            assert k<=len(idx)
            groups.append((idx,k))
    rng=np.random.default_rng(2026121702)
    d=np.zeros(2000)
    for i in range(len(d)):
        d[i]=sum(wt[rng.choice(idx,k,replace=False)].sum() for idx,k in groups)
    value=wt[chosen].sum()
    return {"q05_med_q95":list(np.quantile(d,[.05,.5,.95])),
            "weak_percentile":float((d<=value+1e-14).mean()),"strata_with_actions":len(groups)}
def replay(p,key,step):
    with np.load(p,allow_pickle=False) as a:
        t=a["t"];y=a["y"];prior=a["prior"];b=a[key]>prior
        assert t.max()<utc(2022)
        candidates=sorted(k for k in a.files if k not in ("t","y","prior","constant",key))
        assert len(candidates)==7
        fit=(t>=utc(2017))&(t<utc(2020))
        fit_rates={k:float(((a[k]>prior)!=b)[fit].mean()) for k in candidates}
        winner=min(candidates,key=lambda k:(-fit_rates[k],k))
        disagreement=(a[winner]>prior)!=b
        margin=np.abs(a[winner]-prior)
    threshold=float(np.quantile(margin[fit&disagreement],2/3))
    keep=disagreement&(margin>=threshold)
    out={"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"base":key,"selected":winner,"train_disagreement":fit_rates,"margin_q2_3":threshold,"slices":{}}
    for l,lo,hi in (("2020",2020,2021),("2021",2021,2022),("pool",2020,2022)):
        scope=(t>=utc(lo))&(t<utc(hi))
        yt=y[scope]; orig=b[scope]==yt
        row={"rows":len(yt),"reference":ba(yt,orig)}
        for name,f in (("selected",keep),("always_challenge",disagreement)):
            x=f[scope]; correct=orig^x; d=correct.astype(int)-orig.astype(int)
            row[name]={"score":ba(yt,correct),"lift":ba(yt,d),"switches":int(x.sum()),
                       "repairs":int((d==1).sum()),"harms":int((d==-1).sum())}
            if l=="pool":row[name]["interval90"]=bootstrap(yt,d,7*86400//step)
        if l=="pool":row["matched"]=matched(yt,b[scope],disagreement[scope],keep[scope],t[scope])
        out["slices"][l]=row
    return out
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--h1",type=Path,required=True);p.add_argument("--d1",type=Path,required=True)
    a=p.parse_args()
    print(json.dumps({"H+1":replay(a.h1,"cut",3600),"J+1":replay(a.d1,"additive",86400)},indent=2))
