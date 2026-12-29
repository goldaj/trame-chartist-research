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
















NAMES=["LAST","COUNT","PRICE","VOLUME","FLAT","CONTRAST","CONTRAST-FLAT","LAST-CONTRAST","LAST-CONTRAST-FLAT","COND-ROT","GLOBAL-ROT"]
SIZES=[2,18,5,5,4,5,20,10,40,40,40]
def band(x):return 0 if x<-.25 else 1 if x<0 else 2 if x==0 else 3 if x<=.25 else 4
def mb(x):return 0 if not x else 1 if x<=.125 else 2 if x<=.25 else 3
def residual(r,v):
    a=sum(map(abs,r));w=sum(v)
    if a==0 or w==0:return 0,0,1 if w else 0,0
    p=sum(r)/a;b=sum(float(y)*((x>0)-(x<0)) for x,y in zip(r,v))/float(w);f=float(sum(y for x,y in zip(r,v) if not x)/w)
    plus=sum(abs(x)/a-float(y/w) for x,y in zip(r,v) if x>0)
    minus=sum(abs(x)/a-float(y/w) for x,y in zip(r,v) if x<0)
    assert abs(plus+minus-f)<1e-10 and abs(plus-minus-(p-b))<1e-10
    return p,b,f,p-b
def feature(z,i):
    r=[(z[k][0]-z[k-1][0])/z[k-1][0] for k in range(i-7,i+1)];v=[z[k][4] for k in range(i-7,i+1)]
    inds=[j for j,x in enumerate(r) if x];u=v.copy()
    for k,j in enumerate(inds):u[j]=v[inds[k-1]]
    x=residual(r,v);cr=residual(r,u);gr=residual(r,[v[-1],*v[:-1]])
    assert abs(x[2]-cr[2])<1e-12
    last=int(r[-1]>0);cnt=sum(x>0 for x in r);m=mb(x[2]);k=band(x[3])
    return last,9*last+cnt,band(x[0]),band(x[1]),m,k,k*4+m,last*5+k,last*20+4*k+m,last*20+4*band(cr[3])+m,last*20+4*band(gr[3])+mb(gr[2])
def fit(x,y,k):
    counts=np.array([np.bincount(x[y==q],minlength=k) for q in (0,1)])
    f=counts+4/k;f/=f.sum(axis=1)[:,None];return f[1]/f.sum(axis=0)
def ba(v,y):return .5*(v[...,y==0].mean(axis=-1)+v[...,y==1].mean(axis=-1))
def run(roots):
    rows=read(roots);ts=sorted(rows);stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    segments=[];seg=[]
    for t in ts:
        if seg and t-seg[-1]!=3600:segments.append(seg);seg=[]
        seg.append(t)
    if seg:segments.append(seg)
    fix=0;bases=[]
    for seg in segments:
        z=[rows[t] for t in seg]
        for i in range(128,len(seg)-1):
            k=feature(z,i);assert all(0<=x<s for x,s in zip(k,SIZES))
            if i%31==0:assert k==feature(z[:i+1],i);fix+=1
            bases.append((seg[i+1],int(z[i+1][0]>z[i][0]),*k))
    fixture=0
    from itertools import product
    for r in product((-1,0,1),repeat=6):
        if not any(r):continue
        inds=[j for j,x in enumerate(r) if x]
        for n in range(1,64):
            v=[(n>>i)&1 for i in range(6)];u=v.copy()
            for k,j in enumerate(inds):u[j]=v[inds[k-1]]
            assert abs(residual(r,v)[2]-residual(r,u)[2])<1e-12;fixture+=1
    A=np.array(bases);T=A[:,0];Y=A[:,1];K=A[:,2:]
    tr=T<stamp(2018,7);unused=(T>=stamp(2018,7))&(T<stamp(2019,1))
    f=[fit(K[tr,j],Y[tr],k) for j,k in enumerate(SIZES)]
    P=np.stack([m[K[:,j]] for j,m in enumerate(f)]);D=P>.5
    output=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=(T>=lo)&(T<hi);y=Y[te];d=D[:,te];n=len(y);day=T[te]//86400;ok=(d==y[None,:]).astype(int)
        rng=np.random.default_rng(20261229+k);ix=np.concatenate([(rng.integers(0,n,(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n],axis=1).reshape(1000,-1)[:,:n]
        results=[]
        for j,name in enumerate(NAMES):
            def cmp(b):
                diff=ok[j]-ok[b];yy=y[ix];dd=diff[ix];cnt0=(yy==0).sum(axis=1);cnt1=(yy==1).sum(axis=1)
                vals=.5*((dd*(yy==0)).sum(axis=1)/cnt0+(dd*(yy==1)).sum(axis=1)/cnt1)
                return dict(delta=float(ba(diff,y)),lower=float(np.sort(vals)[int(.05*len(vals))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()))
            results.append(dict(name=name,ba=float(ba(ok[j],y)),vsLAST=cmp(0),vsCOUNT=cmp(1),vsPRICE=cmp(2),vsFLAT=cmp(4),vsCOND=cmp(9),vsGLOBAL=cmp(10)))
        kz=K[te];flat=kz[:,4]>0;base=ok[0].astype(bool);u=base|(ok[1:9]>0).any(axis=0)
        output.append(dict(window=['2019AugSep','2019NovDec'][k],n=n,results=results,flat=int(flat.sum()),trainFlat=int((K[tr,4]>0).sum()),condChanges=int((kz[:,8]!=kz[:,9]).sum()),globalChanges=int((kz[:,8]!=kz[:,10]).sum()),rotDifferences=int((kz[:,9]!=kz[:,10]).sum()),rotDecisionDifferences=int((d[9]!=d[10]).sum()),oracle=float(ba(u,y)),flatCases=[int((flat&(y==q)).sum()) for q in (0,1)]))
    return dict(prefix=fix,fixtures=fixture,hashes=HASHES,train=int(tr.sum()),unused=int(unused.sum()),windows=output)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
