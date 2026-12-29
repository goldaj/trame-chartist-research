"""H1 candle interval relation, frozen D1 transport."""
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
            rows[t]=(int(vals[3]),int(vals[1]),int(vals[2]),int(vals[0]))
    return rows











NAMES=["LAST","COUNT8","RANGE","BODY","UNORIENTED","DISAGREE","LAG","JOINT"]
SIZES=[2,18,14,14,8,4,14,98]
inverse=[1,0,3,2,5,4,6];reflect=[1,0,2,3,5,4,6];coarse=[0,0,1,1,2,2,3]
def rel(a,b):
    if b[1]<a[0]:return 0
    if b[0]>a[1]:return 1
    if a==b:return 6
    if b[0]>=a[0] and b[1]<=a[1]:return 2
    if b[0]<=a[0] and b[1]>=a[1]:return 3
    return 4 if b[0]>a[0] else 5
def R(r):return (r[2],r[1])
def B(r):return (min(r[0],r[3]),max(r[0],r[3]))
def key(rr,i):
    a=rel(R(rr[i-1]),R(rr[i]));b=rel(B(rr[i-1]),B(rr[i]));l=rel(R(rr[i-2]),R(rr[i-1]))
    s=int(rr[i][0]>rr[i-1][0]);n=sum(rr[q][0]>rr[q-1][0] for q in range(i-7,i+1))
    return (s,9*s+n,7*s+a,7*s+b,4*s+coarse[a],2*s+int(a!=b),7*s+l,49*s+7*a+b)
def fixture():
    iv=[(a,b) for a in range(6) for b in range(a,6)]
    n=0
    for a in iv:
        for b in iv:
            k=rel(a,b)
            assert rel(b,a)==inverse[k]
            assert rel((-a[1],-a[0]),(-b[1],-b[0]))==reflect[k]
            assert rel(tuple(2*v+3 for v in a),tuple(2*v+3 for v in b))==k
            n+=1
    assert n==441
    return dict(n=n)
def run(roots):
    fx=fixture();rows=read(roots);ts=sorted(rows);cc=[rows[t][0] for t in ts];cases=[];seg=[]
    def flush(seg):
        if len(seg)<40:return
        x=[int(cc[b]>cc[a]) for a,b in zip(seg,seg[1:])];rr=[rows[ts[q]] for q in seg]
        for i in range(38,len(seg)-1):
            k=key(rr,i)
            if i%97==0:assert key(rr[:i+1],i)==k
            assert all(0<=v<m for v,m in zip(k,SIZES))
            cases.append((ts[seg[i+1]],x[i],k))
    for i,t in enumerate(ts):
        if i and t-ts[i-1]!=3600:flush(seg);seg=[]
        seg.append(i)
    flush(seg)
    T=np.array([r[0] for r in cases]);y=np.array([r[1] for r in cases]);X=np.array([r[2] for r in cases]).T
    stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    tr=T<stamp(2019,1);out=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=(T>=lo)&(T<hi);z=y[te];n=len(z);p=[];supports=[];unseen=[]
        for j,(x,s) in enumerate(zip(X,SIZES)):
            counts=np.array([np.bincount(x[tr&(y==q)],minlength=s) for q in (0,1)])
            supports.append(int((counts.sum(axis=0)>0).sum()));unseen.append(int((counts.sum(axis=0)[x[te]]==0).sum()))
            f=counts+4/s;f/=f.sum(axis=1)[:,None];p.append(f[1,x[te]]/(f[0,x[te]]+f[1,x[te]]))
        d=np.array(p)>.5
        rng=np.random.default_rng(20261228+k);bi=((rng.integers(0,n,size=(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        def BA(v):return float((v[z==0].mean()+v[z==1].mean())/2)
        def delta(a,b):
            v=(a==z).astype(int)-(b==z).astype(int);yy=z[bi];vv=v[bi];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);ba=.5*((vv*(yy==0)).sum(axis=1)[ok]/n0[ok]+(vv*(yy==1)).sum(axis=1)[ok]/n1[ok]);return dict(delta=BA(v),lower=float(np.sort(ba)[int(.05*len(ba))]),repairs=int((v==1).sum()),harms=int((v==-1).sum()),flips=int((a!=b).sum()))
        out.append(dict(window=['2019AugSep','2019NovDec'][k],train=int(tr.sum()),n=n,rangeBodyDiff=int((X[2,te]!=X[3,te]).sum()),rangeLagDiff=int((X[2,te]!=X[6,te]).sum()),classes=np.bincount(z,minlength=2).tolist(),results=[dict(name=name,ba=BA(d[i]==z),nll=float(-np.log(np.where(z==1,p[i],1-p[i])).mean()),support=supports[i],unseen=unseen[i],vsLAST=delta(d[i],d[0]),vsCOUNT=delta(d[i],d[1]),vsRANGE=delta(d[i],d[2]),vsBODY=delta(d[i],d[3]),vsUNORIENTED=delta(d[i],d[4]),vsLAG=delta(d[i],d[6])) for i,name in enumerate(NAMES)]))
    return dict(fixtures=fx,hashes=HASHES,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
