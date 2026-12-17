#!/usr/bin/env python3
"""Cboe equity-index activity decomposition discovery replay; no 2022+ data."""
from pathlib import Path
import argparse
import hashlib
import json
import numpy as np
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

D=86400
def utc(s): return int(pd.Timestamp(s,tz="UTC").timestamp())
def logit(p):
    p=np.clip(p,1e-8,1-1e-8)
    return np.log(p/(1-p))
def verify(path,key):
    a=pd.read_csv(path,skiprows=2)
    a.columns=a.columns.str.strip()
    a["DATE"]=pd.to_datetime(a["DATE"].str.strip(),format="%m/%d/%Y",utc=True)
    a=a.set_index("DATE").sort_index()
    assert a.index.is_unique and (a["CALL"]>0).all() and (a["PUT"]>0).all()
    assert (a.CALL+a.PUT==a.TOTAL).all()
    return pd.DataFrame({"skew":np.log(a.PUT/a.CALL),"size":np.log(a.TOTAL)})

def balanced(y,v):
    return sum(v[y==c].mean() for c in (0,1))/2
def bootstrap(y,delta,week):
    n=len(y); span=np.arange(week); rng=np.random.default_rng(7261217)
    vals=[]
    for _ in range(2000):
        i=(rng.integers(0,n,int(np.ceil(n/week)))[:,None]+span).ravel()[:n]%n
        if y[i].any() and not y[i].all():
            vals.append(balanced(y[i],delta[i]))
    return list(np.quantile(vals,[.05,.95]))

def replay(bank,base,step,feat):
    with np.load(bank,allow_pickle=False) as a:
        t=a["t"]; y=a["y"]; p=a[base]; prior=a["prior"]
    assert t.max()<utc("2022-01-01")
    origin=t-step
    release=feat.index.asi8//10**9 + 2*D
    sel=np.searchsorted(release,origin,side="right")-1
    keep=(sel>=0) & (origin<release[-1]+D)
    sel=np.maximum(0,sel)
    keep &= (origin-release[sel]<=5*D)
    v=feat.to_numpy()[sel]
    keep &= np.isfinite(v).all(axis=1)
    fit=keep & (t<utc("2018-01-01")) & (t>=utc("2017-01-01"))
    test=keep & (t>=utc("2018-01-01"))
    cutoff=float(y[fit].mean())
    prior_feature=(logit(p)-logit(prior))[:,None]
    pred={"reference":p>prior}
    for name,x in (("refit",prior_feature),("skew",np.column_stack([prior_feature,v[:,:2]])),
                   ("total_activity",np.column_stack([prior_feature,v[:,2:4]])),
                   ("joint",np.column_stack([prior_feature,v]))):
        mdl=make_pipeline(StandardScaler(),LogisticRegression(C=1,max_iter=2000))
        mdl.fit(x[fit],y[fit])
        arr=np.zeros(len(y),dtype=bool)
        arr[test]=mdl.predict_proba(x[test])[:,1]>cutoff
        pred[name]=arr
    ans={"fit":int(fit.sum()),"fit_prior":cutoff,"slice":{}}
    for name,start,end in (("2018","2018-01-01","2019-01-01"),
                           ("2019_partial","2019-01-01","2020-01-01"),
                           ("pooled","2018-01-01","2020-01-01")):
        m=test & (t>=utc(start)) & (t<utc(end)); yt=y[m]; ref=pred["reference"][m]==yt
        report={"cases":len(yt),"reference":balanced(yt,ref),"target_min":str(pd.to_datetime(t[m].min(),unit="s",utc=True)),"target_max":str(pd.to_datetime(t[m].max(),unit="s",utc=True))}
        for model in ("refit","skew","total_activity","joint"):
            corr=pred[model][m]==yt; delta=corr.astype(int)-ref.astype(int)
            row={"score":balanced(yt,corr),"lift":balanced(yt,delta),"repairs":int((delta==1).sum()),"harms":int((delta==-1).sum())}
            if name=="pooled":
                row["bootstrap90"]=bootstrap(yt,delta,7*D//step)
            report[model]=row
        ans["slice"][name]=report
    return ans

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ("equity","index","hour","day"):
        parser.add_argument("--"+key, type=Path,required=True)
    a=parser.parse_args()
    eq,ix=verify(a.equity,"eq"),verify(a.index,"ix")
    assert eq.index.equals(ix.index) and str(eq.index[-1].date())=="2019-10-04"
    z=eq-ix
    f=pd.concat([z["skew"]-z["skew"].shift(1).rolling(20).median(),z["skew"].diff(), z["size"]-z["size"].shift(1).rolling(20).median(),z["size"].diff()],axis=1)
    print(json.dumps({"sources":{"equity":hashlib.sha256(a.equity.read_bytes()).hexdigest(),"index":hashlib.sha256(a.index.read_bytes()).hexdigest(),"sessions":len(z)},
                      "H+1":replay(a.hour,"cut",3600,f),"J+1":replay(a.day,"additive",D,f)},indent=2))
if __name__=="__main__":
    main()

