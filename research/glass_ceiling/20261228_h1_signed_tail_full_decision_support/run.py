"""TRAME H1 alphabet transport. Arguments: four directories, frozen native 2018 Q1/2, Q3, Q4, 2019 months."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
import numpy as np
import datetime as dt, calendar, hashlib, json, math, sys
from pathlib import Path
HASHES={
"2018-01":"007da2f49530adc43801bb53ea8965a80b2ec1e8cd6bd140a719bc86e8233d31",
"2018-02":"ebbca787208c4243d878d4e07c41ac4556ea3e5f58fa42bfc12672482a2e27be",
"2018-03":"74b794d2f2221925d3f62094b67de75989acd02a9094a027d7e69e253e35de0d",
"2018-04":"4922175b5b1702a71f4a15753ffe638d163f737c5878f7a9d2fe8923112d28d4",
"2018-05":"f8cd754629a336a713d871d752b9cd574d7871d8991c61d2ae4d73a7c205b5b9",
"2018-06":"cbbfcf080e1476ee9d88694774363b3b4ef428dec42e31102ca64ea3c5b4c31a",
"2018-07":"04a693658b7e06e172afebf06f31444c853688a0dd93193a05913c52f40d50fe",
"2018-08":"44512d29913715dbe653215516c27f162e7417f81450d0a96f3a47eeb6ff091b",
"2018-09":"262158769c85b18d66631cd40c3226fcedb4cdf5e1033b967f79f3d542d4da77",
"2018-10":"afe267689c5e5fe8dc683054a181439ffa6fb6730b26336bd9a3d48b5ed8d025",
"2018-11":"26956a649a77f091cf508f07c6c2640f3c640b78bf9730ae4aabef67a2d941da",
"2018-12":"a0cf4660c1a27fb54e7418bc72b32dcf226f91fee1b20d4af1e128a01bddfc15",
"2019-08":"221616f07d96e6a377e2e45422ede816bef930b075652a043e9f7523b99fb121",
"2019-09":"5d8dd5bac7ca82534f7de3f4303922843397bb3f8db2d7882eaed4d381f6cd2d",
"2019-11":"5fe3f9dbb257dd5e33e3a9a0f1f8c162dea3fd08bb4dad882d5bfb78e53997fd",
"2019-12":"ff3a4e886c00c7b72d98a1ff74a7656996a416a27ceb50e6e33fc882a3e84d79"}
def read(roots):
    rows={}
    for m,h in HASHES.items():
        if m.startswith('2019'):continue
        y,mo=map(int,m.split("-"));root=roots[3 if y==2019 else 0 if mo<=6 else 1 if mo<=9 else 2]
        raw=(Path(root)/(m+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==h,m
        data=json.loads(raw)["data"];assert data["pair"]=="BTC/USD"
        a=data["ohlc"];start=int(dt.datetime(y,mo,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,mo)[1]*24
        assert len(a)==n
        for i,z in enumerate(a):
            t=int(z["timestamp"]);assert t==start+i*3600 and t not in rows
            o,hi,lo,c,v=[float(z[k]) for k in ("open","high","low","close","volume")];assert all(map(math.isfinite,(o,hi,lo,c,v))) and 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0
            rows[t]=(lo,hi,c,v)
    return rows




def fields(a,sign):
    order=np.lexsort((np.arange(16),-a))
    h=sign[order[:4]].sum();l=sign[order[-4:]].sum();total=sign.sum()
    return int(np.sign(h-l)),int(np.sign(4*h-total)),int(np.sign(total))
def run(roots):
    fixtures=0
    for i in range(256):
        a=np.array([1+((i>>(k%8))&1) for k in range(16)],dtype=float)
        for j in range(16):
            b=np.array([1 if (j>>(k%4))&1 else -1 for k in range(16)])
            f=fields(a,b)
            assert fields(4*a+1,b)==f and fields(a,-b)==tuple(-x for x in f);fixtures+=1
    rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);c=w[:,2];r=np.r_[0,np.log(c[1:]/c[:-1])];amp=np.abs(r);b=np.sign(r).astype(int);u=np.r_[0,(np.diff(c)>0).astype(int)]
    valid=np.array([t for t in range(17,len(ts)-1) if ts[t+1]-ts[t-17]==18*3600]);tt=ts[valid+1];y=u[valid+1];last=u[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600)
    a=np.array([fields(amp[t-15:t+1],b[t-15:t+1]) for t in valid])
    rot=np.array([fields(amp[t-15:t+1],np.roll(b[t-15:t+1],1)) for t in valid])
    rev=np.array([fields(amp[t-15:t+1],b[t-15:t+1][::-1]) for t in valid])
    lag=np.array([fields(amp[t-16:t],b[t-16:t]) for t in valid])
    names=["LAST","BAG","TAIL-LOW","TAIL-REST","JOINT","ROT","REVERSE","LAG"];sizes=[2,6,6,6,18,18,18,18]
    x=np.stack([last,3*last+a[:,2]+1,3*last+a[:,0]+1,3*last+a[:,1]+1,9*last+3*(a[:,2]+1)+a[:,0]+1,9*last+3*(a[:,2]+1)+rot[:,0]+1,9*last+3*(a[:,2]+1)+rev[:,0]+1,9*last+3*(a[:,2]+1)+lag[:,0]+1],axis=1)

    assert len(tr)==8742 and len(tr)==len(valid)
    out=[];probs=[]
    for j,k in enumerate(sizes):
        f=np.stack([np.bincount(x[tr[y[tr]==cls],j],minlength=k)+4/k for cls in range(2)]);f/=f.sum(axis=1,keepdims=True)
        p=f[1]/f.sum(axis=0);probs.append(p)
    for j,k in enumerate(sizes):
        p=probs[j];l=np.arange(k)//(k//2);base=probs[0][l]>.5;dec=p>.5;n=np.bincount(x[:,j],minlength=k);observed=n>0;margin=np.where(base,p-.5,.5-p)
        out.append(dict(name=names[j],nominal_cells=k,observed_cells=int(observed.sum()),unobserved_cells=int((~observed).sum()),nominal_alias=int((dec==base).sum()),observed_alias=int(((dec==base)&observed).sum()),unknown_disagreement=int(((dec!=base)&~observed).sum()),min_observed_aligned_margin=float(margin[observed].min()),n_disagree_examples_train=int((n*(dec!=base)).sum()),min_all_aligned_margin=float(margin.min())))
    return dict(train=len(tr),fixtures=fixtures,models=out,source_hashes={k:v for k,v in HASHES.items() if not k.startswith('2019')})
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
