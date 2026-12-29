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












NAMES=["LAST","COUNT8","STATIC","ERR1","ERR8","STREAK","DELAY","STATIC-BAL","ERR1-BAL","ERR8-BAL","STREAK-BAL","DELAY-BAL"]
SIZES=[2,18,2,4,18,10,18]
def decode(p,e):
    run=0
    for v in reversed(e):
        if not v:break
        run=min(4,run+1)
    return (p,2*p+e[-1],9*p+sum(e[-8:]),5*p+run,9*p+sum(e[-9:-1]))
def bal(p,c0,c1,n0,n1,k):
    u=(c0*k+4)*(n1+4);v=(c1*k+4)*(n0+4)
    d=1 if v>u else 0 if v<u else p
    flip=u>v if p else v>u
    assert d==p^int(flip)
    return d
def run(roots):
    nb=0
    for p in (0,1):
        for n0 in range(9):
            for n1 in range(9):
                for a in range(n0+1):
                    for b in range(n1+1):
                        for k in (2,4,10,18):bal(p,a,b,n0,n1,k);nb+=1
    assert nb==16200
    from itertools import product
    nfix=0
    for e in product((0,1),repeat=9):
        for p in (0,1):
            k=decode(p,e);assert all(0<=v<m for v,m in zip(k,SIZES[2:]));assert k[2]%9==sum(e[-8:]);assert k[4]%9==sum(e[-9:-1]);nfix+=1
    rows=read(roots);ts=sorted(rows);stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    segments=[];seg=[]
    for t in ts:
        if seg and t-seg[-1]!=3600:segments.append(seg);seg=[]
        seg.append(t)
    if seg:segments.append(seg)
    bases=[]
    for seg in segments:
        cc=[rows[t][0] for t in seg]
        x=[int(b>a) for a,b in zip(cc,cc[1:])]
        for i in range(8,len(seg)-1):
            s=x[i-1];bases.append((seg[i+1],x[i],s,9*s+sum(x[i-8:i])))
    b=np.array(bases);train=b[:,0]<stamp(2018,7)
    probs=[]
    for j,size in [(2,2),(3,18)]:
        counts=np.array([np.bincount(b[train&(b[:,1]==q),j],minlength=size) for q in (0,1)])
        f=counts+4/size;f/=f.sum(axis=1)[:,None];probs.append(f[1]/f.sum(axis=0))
    cases=[]
    for seg in segments:
        cc=[rows[t][0] for t in seg];x=[int(b>a) for a,b in zip(cc,cc[1:])];err=[]
        for i in range(8,len(seg)-1):
            s=x[i-1];ct=9*s+sum(x[i-8:i]);a=int(probs[0][s]>.5);p=int(probs[1][ct]>.5)
            if i>=38:
                assert len(err)==i-8
                k=decode(p,err)
                if i%97==0:assert decode(p,err[-9:])==k
                cases.append((seg[i+1],x[i],a,p,*k))
            err.append(int(p!=x[i]))
    A=np.array(cases);T=A[:,0];Y=A[:,1];P=A[:,3];R=(T>=stamp(2018,7))&(T<stamp(2019,1));wrong=(P!=Y).astype(int);rules=[]
    for j,size in enumerate(SIZES[2:],4):
        nc=np.bincount(A[R,j],minlength=size);ne=np.bincount(A[R,j],weights=wrong[R],minlength=size);rules.append((ne+2)/(nc+4)>.5)
    br=[];n0=int((R&(Y==0)).sum());n1=int((R&(Y==1)).sum())
    for j,size in enumerate(SIZES[2:],4):
        a,b=[np.bincount(A[R&(Y==q),j],minlength=size) for q in (0,1)]
        br.append(np.array([bal(int(k>=size/2),int(a[k]),int(b[k]),n0,n1,size) for k in range(size)]))
    out=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=(T>=lo)&(T<hi);z=Y[te];p=P[te];n=len(z);d=[A[te,2],p]+[p^rule[A[te,j]] for j,rule in enumerate(rules,4)]+[rule[A[te,j]] for j,rule in enumerate(br,4)]
        rng=np.random.default_rng(20261229+k);bi=((rng.integers(0,n,size=(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        def BA(v):return float((v[z==0].mean()+v[z==1].mean())/2)
        def delta(a,b):
            v=(a==z).astype(int)-(b==z).astype(int);yy=z[bi];vv=v[bi];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);ba=.5*((vv*(yy==0)).sum(axis=1)[ok]/n0[ok]+(vv*(yy==1)).sum(axis=1)[ok]/n1[ok]);return dict(delta=BA(v),lower=float(np.sort(ba)[int(.05*len(ba))]),repairs=int((v==1).sum()),harms=int((v==-1).sum()),flips=int((a!=b).sum()))
        out.append(dict(window=['2019AugSep','2019NovDec'][k],n=n,classes=np.bincount(z,minlength=2).tolist(),errorCount=int((p!=z).sum()),results=[dict(name=name,ba=BA(a==z),vsLAST=delta(a,d[0]),vsCOUNT=delta(a,d[1]),vsSTATIC=delta(a,d[2]),vsRAW=delta(a,d[j-5 if j>=7 else j]),vsBALSTATIC=delta(a,d[7])) for j,(name,a) in enumerate(zip(NAMES,d))]))
    return dict(fixtures=nfix,balanceFixtures=nb,hashes=HASHES,baseTrain=int(train.sum()),routerTrain=int(R.sum()),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
