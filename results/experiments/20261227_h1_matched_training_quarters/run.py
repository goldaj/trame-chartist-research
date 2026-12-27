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
        y,mo=map(int,m.split("-"));root=roots[3 if y==2019 else 0 if mo<=6 else 1 if mo<=9 else 2]
        raw=(Path(root)/(m+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==h,m
        data=json.loads(raw)["data"];assert data["pair"]=="BTC/USD"
        a=data["ohlc"];start=int(dt.datetime(y,mo,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,mo)[1]*24
        assert len(a)==n
        for i,z in enumerate(a):
            t=int(z["timestamp"]);assert t==start+i*3600 and t not in rows
            o,hi,lo,c,v=[float(z[k]) for k in ("open","high","low","close","volume")];assert all(map(math.isfinite,(o,hi,lo,c,v))) and 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0
            rows[t]=c
    return rows
def key(w):return [int(w[-1]),int(np.sum(w)),sum(int(w[j])*(2**(7-j)) for j in range(8))]
allkeys=np.array([key(np.array([(i>>(7-j))&1 for j in range(8)])) for i in range(256)])
sizes=[2,9,256];pri=[np.bincount(allkeys[:,i],minlength=n)*4/256 for i,n in enumerate(sizes)];assert all(p.sum()==4 for p in pri)
def run(roots):
    rows=read(roots);ts=np.array(sorted(rows));c=np.array([rows[t] for t in ts]);l=np.r_[0,(c[1:]>c[:-1]).astype(int)]
    valid=np.array([t for t in range(8,len(ts)-1) if ts[t+1]-ts[t-8]==9*3600]);x=np.array([key(l[t-7:t+1]) for t in valid]);y=l[valid+1];tt=ts[valid+1]
    assert all(key(l[t-7:t+1])==key(np.r_[l[t-7:t+1],1-l[t+1]][:8]) for t in valid)
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    full=np.flatnonzero(tt<stamp(2019,1));quarter=[np.flatnonzero((tt>=stamp(2018,m))&(tt<(stamp(2019,1) if m==10 else stamp(2018,m+3)))) for m in (1,4,7,10)]
    n=4*(min(map(len,quarter))//4);quarters=[q[-n:] for q in quarter]
    mix=np.sort(np.concatenate([q[::4] for q in quarters]));draw=np.sort(np.random.default_rng(20261227).choice(full,size=n,replace=False))
    train=[full]+quarters+[mix,draw];tn=["FULL","Q1","Q2","Q3","Q4","MIX","RANDOM"];assert all(len(q)==n and len(set(q))==n and tt[q[-1]]<stamp(2019,1) for q in train[1:])
    names=["LAST","BAG","WORD"];d=[];info=[]
    for a,q in zip(tn,train):
        for i,k in enumerate(sizes):
            f=np.stack([np.bincount(x[q[y[q]==b],i],minlength=k)+pri[i] for b in (0,1)]);f/=f.sum(axis=1,keepdims=True)
            d.append(f[1,x[:,i]]>f[0,x[:,i]]);info.append(dict(menu=a,model=names[i],n=len(q),support=int(len(set(x[q,i])))))
    d=np.array(d);out=[]
    for j,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        sel=(tt>=lo)&(tt<hi);z=y[sel];ds=d[:,sel];t=tt[sel];k=len(t);assert np.all(np.diff(t)==3600);rng=np.random.default_rng(20261227+j)
        ix=((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        def cmp(a,b):
            diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(z==k)).sum()) for k in (0,1)])
        out.append(dict(name=name,n=k,classes=[int((z==k).sum()) for k in (0,1)],results=[dict(menu=a["menu"],model=a["model"],ba=ba(ds[i]==z),vsLAST=cmp(ds[i],ds[0]),vsFULL=cmp(ds[i],ds[i%3])) for i,a in enumerate(info)]))
    return dict(fixtures="PASS",hashes=HASHES,n=n,quarter_counts=[len(q) for q in quarter],train=info,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
