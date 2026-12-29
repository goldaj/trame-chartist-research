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



















# Range / volume expansion alignment, causal within a completed nine-hour panel.
def ba(ok,y):return .5*(ok[...,y==0].mean(axis=-1)+ok[...,y==1].mean(axis=-1))
def ds(r,v):
    d0=sum(a!=b for a,b in zip(r,v))
    lead=sum(a!=b for a,b in zip(r[1:],v[:-1]))
    lag=sum(a!=b for a,b in zip(r[:-1],v[1:]))
    return d0,lead,lag
def symbol(r,v,l):
    d,a,b=ds(r,v);cl=(a>b)-(a<b)
    return 27*l+3*d+cl+1
def feature(r,v,w,older):
    l=w[-1];d,a,b=ds(r,v)
    rot=v[1:]+v[:1];rev=v[::-1]
    return (l,9*l+sum(w[-8:]),9*l+sum(r),9*l+sum(v),9*l+d,27*l+3*d+(a>b)-(a<b)+1,symbol(r,rot,l),symbol(r,rev,l),symbol(r,older,l),8*l+a,8*l+b,9*l+sum(a!=b for a,b in zip(r,older)))
NAMES=['LAST','COUNT8','RANGE-COUNT','VOL-COUNT','MISMATCH','ALIGN','ALIGN-ROT','ALIGN-REV','ALIGN-OLDER','LEAD','LAG','MISMATCH-OLDER']
K=[2,18,18,18,18,54,54,54,54,16,16,18]
def run(roots):
    rows=read(roots);ts=sorted(rows);stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    segments=[];seg=[]
    for t in ts:
        if seg and t-seg[-1]!=3600:segments.append(seg);seg=[]
        seg.append(t)
    if seg:segments.append(seg)
    support=[set() for _ in NAMES]
    for i in range(1<<16):
        r=[(i>>j)&1 for j in range(8)];v=[(i>>(j+8))&1 for j in range(8)]
        d,a,b=ds(r,v);dd,aa,bb=ds(r[::-1],v[::-1]);assert (dd,aa,bb)==(d,b,a)
        assert ds(v,r)==(d,b,a)
        for l in (0,1):
            w=[0]*7+[l];z=feature(r,v,w,v)
            assert all(0<=x<k for x,k in zip(z,K))
            for j,x in enumerate(z):support[j].add(x)
    assert len(support[5])==len(support[6])==len(support[7])==46
    bases=[];prefix=0
    for seg in segments:
        z=[rows[t] for t in seg]
        for i in range(128,len(seg)-1):
            def feat(data):
                # normalized full high-low to close of preceding bar, compare exact integers
                def rex(j):
                    p,q=data[j],data[j-1]
                    return int((p[1]-p[2])*data[j-2][0]>(q[1]-q[2])*q[0])
                def vex(j):return int(data[j][4]>data[j-1][4])
                r=[rex(j) for j in range(i-7,i+1)];v=[vex(j) for j in range(i-7,i+1)]
                o=[vex(j) for j in range(i-15,i-7)]
                w=[int(data[j][0]>data[j-1][0]) for j in range(i-7,i+1)]
                return feature(r,v,w,o)
            v=feat(z)
            if i%31==0:assert v==feat(z[:i+1]);prefix+=1
            bases.append((seg[i+1],int(z[i+1][0]>z[i][0]),v))
    F=np.array([v for t,y,v in bases]);Y=np.array([y for t,y,v in bases]);T=np.array([t for t,y,v in bases])
    tr=T<stamp(2018,7);assert int(tr.sum())==4215
    def fit(j):
        c=np.zeros((2,K[j]));n=np.bincount(Y[tr],minlength=2)
        for x,t in zip(F[tr,j],Y[tr]):c[t,x]+=1
        assert np.all(c.sum(axis=1)==n)
        p=(c+4/K[j])/(n[:,None]+4)
        return p[1]>p[0]
    models=[fit(j) for j in range(len(NAMES))];out=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=(T>=lo)&(T<hi);y=Y[te];a=F[te];n=len(y);assert n==1335
        d=np.stack([m[a[:,j]] for j,m in enumerate(models)])
        ok=(d==y[None,:]).astype(int);rng=np.random.default_rng(20261229+k);ix=((rng.integers(0,n,(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        res=[]
        for j,name in enumerate(NAMES):
            def cmp(b):
                diff=ok[j]-ok[b];yy=y[ix];dd=diff[ix];cnt0=(yy==0).sum(axis=1);cnt1=(yy==1).sum(axis=1);assert min(cnt0)>0 and min(cnt1)>0
                vals=.5*((dd*(yy==0)).sum(axis=1)/cnt0+(dd*(yy==1)).sum(axis=1)/cnt1)
                return dict(delta=float(ba(diff,y)),lower=float(np.sort(vals)[int(.05*len(vals))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((d[j]!=d[b]).sum()))
            res.append(dict(name=name,ba=float(ba(ok[j],y)),vsLAST=cmp(0),vsCOUNT=cmp(1),vsMISMATCH=cmp(4),vsROT=cmp(6),vsREV=cmp(7)))
        out.append(dict(window=['2019AugSep','2019NovDec'][k],n=n,results=res,diagnostics=dict(trainDistinct=[len(set(F[tr,j])) for j in range(len(NAMES))],unseen=[int(sum(x not in set(F[tr,j]) for x in a[:,j])) for j in range(len(NAMES))],alignCodeDiff=[int((a[:,5]!=a[:,j]).sum()) for j in (6,7,8)])))
    return dict(train=int(tr.sum()),fixtures=65536,prefix=prefix,legalSupport=[len(p) for p in support],hashes=HASHES,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
