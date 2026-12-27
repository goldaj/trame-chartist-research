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

N=[0,1,4,8];NAMES=["LAST","Q0","Q1","Q4","Q8","DIFF","SUPPORT"]
def stream(s):
    c=[np.zeros((2**n,2),dtype=int) for n in N];out=[];hist=[]
    for t,b in enumerate(s):
        if b is None:hist=[];continue
        if len(hist)>=8:
            keys=[sum(v*2**(n-i-1) for i,v in enumerate(hist[-n:])) if n else 0 for n in N]
            q=[(a[k,b]+.5)/(a[k].sum()+1) for a,k in zip(c,keys)];n0=c[3][keys[3]].sum();bins=[0 if v<.4 else 1 if v<.6 else 2 for v in q]
            diff=q[3]-q[1];sup=0 if n0<=10 else 1 if n0<50 else 2
            out.append((t,[b]+[3*b+v for v in bins]+[3*b+(0 if diff<-.05 else 1 if diff<.05 else 2),3*b+sup],q))
            for a,k in zip(c,keys):a[k,b]+=1
        hist.append(b);hist=hist[-8:]
    return out
def run(roots):
    toy=[int(i%3==0) for i in range(30)];a=stream(toy);b=stream(toy[:20]+[1-v for v in toy[20:]])
    assert a[:12]==b[:12] and all(x==.5 for x in a[0][2]);assert abs(a[1][2][0]-(.75 if toy[8]==toy[9] else .25))<1e-12
    gap=stream(toy[:10]+[None]+toy[11:]);assert not any(10<=x[0]<=18 for x in gap)
    rows=read(roots);ts=np.array(sorted(rows));c=np.array([rows[t] for t in ts]);s=[None]+[int(c[t]>c[t-1]) if ts[t]-ts[t-1]==3600 else None for t in range(1,len(ts))]
    data=[]
    for i,(t,w,q) in enumerate(stream(s)):
        if i<365 or t+1>=len(s) or s[t+1] is None:continue
        data.append((ts[t+1],w,s[t+1]))
    cut=int(dt.datetime(2019,1,1,tzinfo=dt.timezone.utc).timestamp());tr=[x for x in data if x[0]<cut];te=[x for x in data if x[0]>=cut];X=np.array([x[1] for x in tr]);Y=np.array([x[2] for x in tr]);E=np.array([x[1] for x in te]);y=np.array([x[2] for x in te])
    dec=[]
    for j,k in enumerate([2,6,6,6,6,6,6]):
        f=np.array([np.bincount(X[Y==a,j],minlength=k)+.5 for a in [0,1]]);f/=f.sum(axis=1,keepdims=True);dec.append(f[1,E[:,j]]>f[0,E[:,j]])
    rng=np.random.default_rng(20261227);ix=((rng.integers(0,len(te),size=(1000,math.ceil(len(te)/24)))[:,:,None]+np.arange(24))%len(te)).reshape(1000,-1)[:,:len(te)];yb=y[ix]
    def ba(ok):return float((ok[y==0].mean()+ok[y==1].mean())/2)
    result=[]
    for j,n in enumerate(NAMES):
        p=dec[j];d=(p==y).astype(int)-(dec[0]==y).astype(int);b=d[ix];s0=((b*(yb==0)).sum(axis=1)/(yb==0).sum(axis=1)+(b*(yb==1)).sum(axis=1)/(yb==1).sum(axis=1))/2
        result.append(dict(name=n,ba=ba(p==y),delta=ba(d),lower=float(np.sort(s0)[50]),flips=int((p!=dec[0]).sum()),repairs=int((d==1).sum()),harms=int((d==-1).sum()),bins=np.bincount(E[:,j]%3,minlength=3).tolist() if j else None))
    return dict(fixtures="PASS",hashes=HASHES,train=len(tr),test=len(te),results=result)
if __name__=="__main__":
    assert len(sys.argv)==5
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
