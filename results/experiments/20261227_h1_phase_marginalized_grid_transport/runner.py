"""TRAME H1 alphabet transport. Arguments: four directories, frozen native 2018 Q1/2, Q3, Q4, 2019 months."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
import numpy as np
import datetime as dt, calendar, hashlib, json, math, sys
from pathlib import Path
from fractions import Fraction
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
            rows[t]=Fraction(z['close'])
    return rows

STEPS=[.0001,.001,.01]
def sg(a,b):return 0 if a<b else 1 if a==b else 2
def one(k,n):return np.eye(n)[k]
def mix(r,g):
    w=min(1.,abs(r)/g);s=sg(r,0);x=np.array([0.,1-w,0.]);x[s]=1. if s==1 else w;assert abs(x.sum()-1)<1e-12;return x
def keys(a,b):
    r=math.log(a)-math.log(b);v=[one(int(a>b),2),one(sg(a,b),3)]
    for g in STEPS:
        v.extend([one(sg(math.floor(math.log(a)/g+p),math.floor(math.log(b)/g+p)),3) for p in (0,.5)])
        v.extend([one(1 if abs(r)<g else sg(r,0),3),mix(r,g)])
    return v
for d in range(-1300,1301,13):
    cnt=np.bincount([sg((phi+d)//1000,phi//1000) for phi in range(1000)],minlength=3)/1000
    assert np.max(np.abs(cnt-mix(d,1000)))<1e-12
    assert np.array_equal(mix(12345+d-12345,1000),mix(d,1000))
def run(roots):
    rows=read(roots);data=[]
    for t in sorted(rows):
        if t-3600 in rows and t+3600 in rows:
            x=keys(rows[t],rows[t-3600]);y=keys(rows[t+3600],rows[t]);data.append((t+3600,x,int(rows[t+3600]>rows[t]),y))
    cut=int(dt.datetime(2019,1,1,tzinfo=dt.timezone.utc).timestamp());tr=[a for a in data if a[0]<cut];te=[a for a in data if a[0]>=cut];yt=np.array([a[2] for a in tr]);y=np.array([a[2] for a in te]);idx=np.arange(len(y))
    names=["LAST","EXACT-TERNARY"]+[f"{s}-{g}" for g in [1,10,100] for s in ["P0","P05","HARD","MIX"]];sz=[2]+[3]*13
    dec=[];features=[]
    for j,k in enumerate(sz):
        t=np.array([a[1][j] for a in tr]);e=np.array([a[1][j] for a in te]);cnt=np.array([t[yt==a].sum(axis=0)+.5 for a in (0,1)]);f=cnt/cnt.sum(axis=1,keepdims=True)
        dec.append((e@f[1]>e@f[0]).astype(int));features.append(e)
    groups=np.split(idx,np.where(np.diff([a[0] for a in te])!=3600)[0]+1);assert len(groups)==2
    rng=np.random.default_rng(20261227);ix=np.concatenate([g[((rng.integers(0,len(g),size=(1000,math.ceil(len(g)/24)))[:,:,None]+np.arange(24))%len(g)).reshape(1000,-1)[:,:len(g)]] for g in groups],axis=1);yy=y[ix]
    def ba(x):return float((x[y==0].mean()+x[y==1].mean())/2)
    def cmp(a,b):
        d=(a==y).astype(int)-(b==y).astype(int);dt=d[ix];s0=((dt*(yy==0)).sum(axis=1)/(yy==0).sum(axis=1)+(dt*(yy==1)).sum(axis=1)/(yy==1).sum(axis=1))/2
        return dict(delta=ba(d),lower=float(np.sort(s0)[50]),flips=int((a!=b).sum()),repairs=int((d==1).sum()),harms=int((d==-1).sum()))
    result=[]
    for j,n in enumerate(names):
        e=features[j];arg=e.argmax(axis=1);fut=np.array([a[3][j] for a in te]).argmax(axis=1)
        result.append(dict(name=n,ba=ba(dec[j]==y),vsLAST=cmp(dec[j],dec[0]),vsEXACT=cmp(dec[j],dec[1]),vsgrid=[cmp(dec[j],dec[j-3]),cmp(dec[j],dec[j-2]),cmp(dec[j],dec[j-1])] if j>=2 and (j-2)%4==3 else None,mixtures=int(((e>0).sum(axis=1)>1).sum()),zero_mass=float(e[:,1].mean()) if j else None,now_disagreement=int(((arg==2)!=features[0][:,1]).sum()) if j else None,label_disagreement=int(((fut==2)!=y).sum()) if j else None))
    return dict(fixtures="PASS",hashes=HASHES,train=len(tr),test=len(te),groups=list(map(len,groups)),results=result)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
