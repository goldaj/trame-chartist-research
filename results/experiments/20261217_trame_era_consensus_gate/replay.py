#!/usr/bin/env python3
"""Frozen cross-era veto on baseline decisions, matched 2020/21 replay."""
import argparse, hashlib, json
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
def utc(y): return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def ba(y,value): return sum(value[y==c].mean() for c in (0,1))/2
def ci90(y,x,width):
    rng=np.random.default_rng(2026121712); n=len(y); means=[]
    for _ in range(2000):
        i=(rng.integers(0,n,int(np.ceil(n/width)))[:,None]+np.arange(width)).ravel()[:n]%n
        yt=y[i]
        if yt.any() and not yt.all(): means.append(ba(yt,x[i]))
    return list(np.quantile(means,[.05,.95]))
def replay(path,name,step):
    with np.load(path,allow_pickle=False) as a:
        t=a["t"]; y=a["y"]; pr=a["prior"]; p=a[name]; b=p>pr
        other=[k for k in a.files if k not in ("t","y","prior","constant",name)]
        assert len(other)==7
        opp=sum((a[k]>pr)!=b for k in other)
    assert t.max()<utc(2022) and (np.diff(t)>=step).all()
    margin=np.abs(p-pr)
    threshold=float(np.median(margin[(t>=utc(2017))&(t<utc(2018))]))
    cell=(4*b.astype(int)+2*(margin>threshold)+(opp>=6)).astype(int)
    cell[opp<4]=-1
    miss=b!=y
    def support(lo,hi):
        scope=(t>=utc(lo)) & (t<utc(hi))
        return [(int((scope&(cell==j)).sum()),int((scope&(cell==j)&miss).sum())) for j in range(8)]
    def passed(stats):
        return {i for i,(n,k) in enumerate(stats) if n>=12 and 5*k>=3*n}
    train={str(j):support(j,j+1) for j in range(2017,2020)}
    pooled=support(2017,2020)
    allow={"consensus":set.intersection(*(passed(v) for v in train.values())),
           "pooled":passed(pooled),"2019":passed(train["2019"])}
    ans={"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"base":name,"confidence_median":threshold,
         "roster":other,"support":[{"cell":j,"year_n_miss":{k:v[j] for k,v in train.items()},"pool_n_miss":pooled[j]} for j in range(8)],
         "eligible_cells":{k:sorted(v) for k,v in allow.items()},"slices":{}}
    for l,lo,hi in (("2020",2020,2021),("2021",2021,2022),("pooled",2020,2022)):
        scope=(t>=utc(lo)) & (t<utc(hi)); yt=y[scope]; orig=~miss[scope]
        report={"rows":int(scope.sum()),"reference":ba(yt,orig),"majority_alt":int((scope & (cell>=0)).sum())}
        for k,chosen in allow.items():
            flipped=np.isin(cell[scope],list(chosen))
            good=orig^flipped
            d=good.astype(int)-orig.astype(int)
            row={"score":ba(yt,good),"lift":ba(yt,d),"switches":int(flipped.sum()),
                 "repairs":int((d==1).sum()),"harms":int((d==-1).sum())}
            if l=="pooled": row["interval90"]=ci90(yt,d,7*86400//step)
            report[k]=row
        ans["slices"][l]=report
    return ans
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--h1",type=Path,required=True);p.add_argument("--d1",type=Path,required=True)
    a=p.parse_args()
    print(json.dumps({"H+1":replay(a.h1,"cut",3600),"J+1":replay(a.d1,"additive",86400)},indent=2))
