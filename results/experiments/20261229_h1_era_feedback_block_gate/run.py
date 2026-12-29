"""Causal paired block gate for monthly frozen H1 decoders."""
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
            from decimal import Decimal
            vals=[Decimal(str(z[k]))*100_000_000 for k in ("open","high","low","close")]
            assert all(v==v.to_integral_value() for v in vals)
            rows[t]=(int(vals[3]),int(vals[1]),int(vals[2]),int(vals[0]),Decimal(str(z['volume'])))
    return rows















from itertools import product
NAMES=["LAST-FULL","COUNT-FULL","BEST90","WORST90","GATE-3","GATE-2","GATE-1","GATE-3-LAG30","GATE-3-ANTI","GATE-3-RECENT"]
def feature(z,i):
    a=[int(z[k][0]>z[k-1][0]) for k in range(i-7,i+1)]
    return a[-1],9*a[-1]+sum(a)
def fixtures():
    n=0
    for v in product(range(-2,3),repeat=3):
        q=sum(x>0 for x in v);assert (q>=3)==(min(v)>0);assert not(q>=3) or q>=2;assert not(q>=2) or q>=1;n+=1
    return n
def tables(x,y,k):
    counts=np.array([np.bincount(x[y==q],minlength=k) for q in (0,1)])
    f=counts+4/k;f/=f.sum(axis=1)[:,None];return f[1]/f.sum(axis=0)
def run(roots):
    rows=read(roots);ts=sorted(rows);stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    segments=[];seg=[]
    for t in ts:
        if seg and t-seg[-1]!=3600:segments.append(seg);seg=[]
        seg.append(t)
    if seg:segments.append(seg)
    bases=[];fix=0
    for seg in segments:
        z=[rows[t] for t in seg]
        for i in range(8,len(seg)-1):
            k=feature(z,i);assert 0<=k[0]<2 and 0<=k[1]<18
            if i>=128 and i%31==0:assert k==feature(z[:i+1],i);fix+=1
            bases.append((seg[i+1],int(z[i+1][0]>z[i][0]),i,*k))
    A=np.array(bases);T=A[:,0];Y=A[:,1];warm=A[:,2]>=128;K=A[:,3:]
    tr=(T<stamp(2018,7))&warm;unused=(T>=stamp(2018,7))&(T<stamp(2019,1))&warm
    parts=[(T>=stamp(2018,m))&(T<stamp(2018,m+1))&warm for m in range(1,7)]
    assert np.array_equal(np.logical_or.reduce(parts),tr) and all(p.sum()>=180 for p in parts)
    f=[tables(K[tr,j],Y[tr],k) for j,k in [(0,2),(1,18)]]
    models=[(f[1],1)]+[(tables(K[p,j],Y[p],k),j) for p in parts for j,k in [(0,2),(1,18)]]
    last=(f[0][K[:,0]]>.5).astype(int);ct=(f[1][K[:,1]]>.5).astype(int)
    dp=np.stack([(f[K[:,j]]>.5).astype(int) for f,j in models]);diff=(dp==Y).astype(int)-(last==Y).astype(int)
    def BA(v,y):
        return .5*(v[...,y==0].mean(axis=-1)+v[...,y==1].mean(axis=-1)) if len(np.unique(y))==2 else np.zeros(v.shape[:-1])
    def select(at,delay=0):
        start=at-delay-90;end=at-delay;assert T[end-1]<T[at] and T[start]>=stamp(2018,7) and T[end-1]-T[start]==89*3600
        z=Y[start:end];v=diff[:,start:end];ss=BA(v,z);bs=np.stack([BA(v[:,30*k:30*(k+1)],z[30*k:30*(k+1)]) for k in range(3)],axis=1)
        order=sorted(range(len(models)),key=lambda j:(ss[j],j),reverse=True)
        def gate(n):return next((j for j in order if ss[j]>0 and (bs[j]>0).sum()>=n),-1)
        return order[0],order[-1],gate(3),gate(2),gate(1)
    out=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=np.flatnonzero((T>=lo)&(T<hi)&warm);y=Y[te];d=[];cs=[]
        for at in te:
            b,w,g3,g2,g1=select(at);lag=select(at,30)[2];assert (g3<0 or g2>=0) and (g2<0 or g1>=0)
            s=int(last[at]);pred=lambda j:int(dp[j,at]) if j>=0 else s
            d.append([s,int(ct[at]),pred(b),pred(w),pred(g3),pred(g2),pred(g1),pred(lag),1-pred(g3) if g3>=0 else s,pred(len(models)-1) if g3>=0 else s]);cs.append([-1,0,b,w,g3,g2,g1,lag,g3,len(models)-1 if g3>=0 else -1])
        d=np.asarray(d);cs=np.asarray(cs);n=len(y)
        rng=np.random.default_rng(20261229+k);bi=((rng.integers(0,n,size=(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        def delta(a,b):
            v=(a==y).astype(int)-(b==y).astype(int);yy=y[bi];vv=v[bi];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);ba=.5*((vv*(yy==0)).sum(axis=1)[ok]/n0[ok]+(vv*(yy==1)).sum(axis=1)[ok]/n1[ok]);return dict(delta=float(BA(v,y)),lower=float(np.sort(ba)[int(.05*len(ba))]),repairs=int((v==1).sum()),harms=int((v==-1).sum()),flips=int((a!=b).sum()))
        out.append(dict(window=['2019AugSep','2019NovDec'][k],n=n,results=[dict(name=name,ba=float(BA(d[:,j]==y,y)),active=int((cs[:,j]>=0).sum()),switches=int(np.count_nonzero(np.diff(cs[:,j]))),vsLAST=delta(d[:,j],d[:,0]),vsCOUNT=delta(d[:,j],d[:,1]),vsBEST=delta(d[:,j],d[:,2]),vsLAG=delta(d[:,j],d[:,7]),vsANTI=delta(d[:,j],d[:,8]),vsRECENT=delta(d[:,j],d[:,9])) for j,name in enumerate(NAMES)]))
    return dict(prefix=fix,synthetic=fixtures(),hashes=HASHES,baseTrain=int(tr.sum()),trainMonths=[int(p.sum()) for p in parts],unused=int(unused.sum()),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
