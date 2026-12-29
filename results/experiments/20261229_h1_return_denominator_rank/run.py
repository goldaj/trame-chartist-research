"""Same-hour sign recurrence, equal-cardinality artificial period controls."""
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













from fractions import Fraction
from itertools import product
NAMES=["LAST","COUNT8","A-MAX","S-MAX","L-MAX","A-VOTE","S-VOTE","L-VOTE","JOINT-MAX","JOINT-VOTE"]
SIZES=[2,18,4,4,4,4,4,4,8,8]
def ranks(p,kind):
    return sorted([(Fraction(abs(c-q),q if kind==0 else c+q if kind==1 else min(c,q)),i,int(c>q)) for i,(q,c) in enumerate(zip(p,p[1:]))])
def vote(a):return int(sum((i+1)*v[2] for i,v in enumerate(a))>len(a)*(len(a)+1)/4)
def fixtures():
    n=0
    for p in product(range(1,6),repeat=4):
        assert [x[1] for x in ranks(p,1)]==[x[1] for x in ranks(p,2)]
        n+=1
    return n
def feature(z,i):
    p=[v[0] for v in z[i-8:i+1]];s=int(p[-1]>p[-2]);a=[ranks(p,j) for j in range(3)]
    assert [x[1] for x in a[1]]==[x[1] for x in a[2]]
    n=sum(v[2] for v in a[0]);m=[v[-1][2] for v in a];v=[vote(q) for q in a]
    return [s,9*s+n,*[2*s+x for x in m],*[2*s+x for x in v],4*s+2*m[0]+m[1],4*s+2*v[0]+v[1]]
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
        for i in range(100,len(seg)-1):
            k=feature(z,i);assert all(0<=v<m for v,m in zip(k,SIZES))
            if i%31==0:assert k==feature(z[:i+1],i);fix+=1
            r=(z[i+1][0]-z[i][0])/z[i][0]
            bases.append((seg[i+1],int(z[i+1][0]>z[i][0]),abs(r),*k))
    A=np.array(bases);T=A[:,0].astype(np.int64);Y=A[:,1].astype(int);M=A[:,2];K=A[:,3:].astype(int)
    tr=T<stamp(2018,7);R=(T>=stamp(2018,7))&(T<stamp(2019,1))
    probs=[]
    for j,size in enumerate(SIZES):
        counts=np.array([np.bincount(K[tr&(Y==q),j],minlength=size) for q in (0,1)])
        f=counts+4/size;f/=f.sum(axis=1)[:,None];probs.append(f[1]/f.sum(axis=0))
    probabilities=np.column_stack([p[K[:,j]] for j,p in enumerate(probs)])
    allD=(probabilities>.5).astype(int);assert np.array_equal(allD[:,3],allD[:,4]) and np.array_equal(allD[:,6],allD[:,7]);out=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=(T>=lo)&(T<hi);z=Y[te];d=allD[te];n=len(z)
        rng=np.random.default_rng(20261229+k);bi=((rng.integers(0,n,size=(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        def BA(v):return float((v[z==0].mean()+v[z==1].mean())/2)
        def delta(a,b):
            v=(a==z).astype(int)-(b==z).astype(int);yy=z[bi];vv=v[bi];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);ba=.5*((vv*(yy==0)).sum(axis=1)[ok]/n0[ok]+(vv*(yy==1)).sum(axis=1)[ok]/n1[ok]);return dict(delta=BA(v),lower=float(np.sort(ba)[int(.05*len(ba))]),repairs=int((v==1).sum()),harms=int((v==-1).sum()),flips=int((a!=b).sum()))
        out.append(dict(window=['2019AugSep','2019NovDec'][k],n=n,differentMAX=int((K[te,2]!=K[te,3]).sum()),differentVOTE=int((K[te,5]!=K[te,6]).sum()),classes=np.bincount(z,minlength=2).tolist(),results=[dict(name=name,ba=BA(d[:,j]==z),vsLAST=delta(d[:,j],d[:,0]),vsCOUNT=delta(d[:,j],d[:,1]),vsAMAX=delta(d[:,j],d[:,2]),vsAVOTE=delta(d[:,j],d[:,5])) for j,name in enumerate(NAMES)]))
    return dict(fixtures=fix,synthetic=fixtures(),hashes=HASHES,baseTrain=int(tr.sum()),unused=int(R.sum()),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
