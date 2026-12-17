#!/usr/bin/env python3
"""Causal miss-streak vote routing on frozen private forecast banks."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
D=86400
def utc(year):
    return int(datetime(year,1,1,tzinfo=timezone.utc).timestamp())
def balanced(y,x):
    return sum(x[y==b].mean() for b in (0,1))/2
def ci90(y,x,step):
    n=len(y); width=7*D//step
    rng=np.random.default_rng(20261217); means=[]
    for _ in range(2000):
        i=(rng.integers(0,n,int(np.ceil(n/width)))[:,None]+np.arange(width)).ravel()[:n]%n
        yt=y[i]
        if yt.any() and not yt.all():
            means.append(balanced(yt,x[i]))
    return list(np.quantile(means,[.05,.95]))
def replay(p,basekey,step):
    a=np.load(p,allow_pickle=False)
    t=a["t"]; y=a["y"]; prior=a["prior"]; base=a[basekey]>prior
    assert t.max()<utc(2022) and (np.diff(t)>=step).all()
    roster=[k for k in a.files if k not in ("t","y","prior","constant",basekey)]
    assert len(roster)==7
    agree_opposite=sum((a[k]>prior)!=base for k in roster)>=4
    miss=base!=y
    # streak[j] available immediately after target j's close
    streak=np.zeros(len(t),dtype=np.int16)
    for j in range(len(t)):
        if miss[j]:
            streak[j]=1+(streak[j-1] if j and t[j]-t[j-1]==step else 0)
    # Exact timestamp match ensures a gap is never carried across the origin.
    def trigger(lag):
        desired=t-(lag+1)*step
        idx=np.searchsorted(t,desired)
        return (t[idx]==desired) & (streak[idx]>=4)
    prim=trigger(0); late=trigger(7)
    flips={"vote_confirmed":prim&agree_opposite,"unconditional":prim,"delayed":late&agree_opposite}
    res={"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"base":basekey,"other_roster":roster,"slices":{}}
    for l,lo,hi in (("2020",2020,2021),("2021",2021,2022),("pooled",2020,2022)):
        use=(t>=utc(lo)) & (t<utc(hi))
        yt=y[use]; aok=~miss[use]
        row={"rows":int(use.sum()),"benchmark":balanced(yt,aok),"triggers":int(prim[use].sum()),"delayed_triggers":int(late[use].sum())}
        for name,f in flips.items():
            same=(base^f)[use]==yt
            d=same.astype(int)-aok.astype(int)
            row[name]={"accuracy":balanced(yt,same),"lift":balanced(yt,d),"switches":int(f[use].sum()),"repairs":int((d==1).sum()),"harms":int((d==-1).sum())}
            if l=="pooled": row[name]["interval90"]=ci90(yt,d,step)
        res["slices"][l]=row
    return res
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--h1",type=Path,required=True);p.add_argument("--d1",type=Path,required=True)
    a=p.parse_args()
    print(json.dumps({"H+1":replay(a.h1,"cut",3600),"J+1":replay(a.d1,"additive",D)},indent=2))
