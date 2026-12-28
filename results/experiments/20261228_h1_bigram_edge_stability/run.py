"""H1 splice robustness clock. Four pinned Bitstamp native directories."""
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
            rows[t]=(int(vals[3]),Decimal(str(z['volume'])))
    return rows










from itertools import product
def mask(a):
    m=0
    for i in range(1,len(a)):m|=1<<(2*a[i-1]+a[i])
    return m
def emit(a):
    m=0;start=0
    for k in range(len(a)-1,0,-1):
        m|=1<<(2*a[k-1]+a[k])
        if m==15:start=k-1;break
    b=a[start:];n=len(b);clock=4 if m!=15 else 0 if n<=5 else 1 if n<=8 else 2 if n<=12 else 3
    c=sum(b);return n,clock,2*b[0]+b[1],0 if 3*c<=n else 1 if 3*c<=2*n else 2,m
NAMES=["LAST","CLOCK","EDGE","COUNT","FIX8","LAG","MASK"];SIZES=[2,10,40,30,8,40,32]
def key(a,b):
    l=a[-1];n,c,e,k,m=emit(a);_,pc,pe,_,_=emit(b)
    return (l,5*l+c,20*l+4*c+e,15*l+3*c+k,4*l+2*a[8]+a[9],20*l+4*pc+pe,16*l+m),n,m==15
def fixture():
    h=[0]*17;closed=0
    for a in product(range(2),repeat=16):
        n,c,e,k,m=emit(a);v=emit(tuple(1-x for x in a))
        b=a[16-n:];assert mask(b)==m and (mask(b[1:])!=15 if m==15 else n==16)
        assert v[0]==n and v[1]==c and v[2]==3-e and v[4]==sum(1<<(3-j) for j in range(4) if m&(1<<j))
        h[n]+=1;closed+=m==15
    assert closed==60344 and h==[0,0,0,0,0,8192,10240,9216,7680,6144,4864,3840,3040,2416,1928,1544,6432]
    return dict(n=sum(h),closed=closed,hist=h)
def run(roots):
    fx=fixture();rows=read(roots);ts=sorted(rows);cc=[rows[t][0] for t in ts];dd=[int(y>x) for x,y in zip(cc,cc[1:])];cases=[]
    for i in range(17,len(ts)-1):
        if ts[i+1]-ts[i-17]!=18*3600:continue
        k,n,closed=key(dd[i-16:i],dd[i-17:i-1]);assert all(0<=v<s for v,s in zip(k,SIZES))
        cases.append((ts[i+1],dd[i],k,n,closed))
    T=np.array([r[0] for r in cases]);y=np.array([r[1] for r in cases]);X=np.array([r[2] for r in cases]).T
    lengths=np.array([r[3] for r in cases]);closed=np.array([r[4] for r in cases])
    stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    tr=T<stamp(2019,1);out=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=(T>=lo)&(T<hi);z=y[te];n=len(z);p=[];supports=[];unseen=[]
        for x,s in zip(X,SIZES):
            counts=np.array([np.bincount(x[tr&(y==q)],minlength=s) for q in (0,1)])
            supports.append(int((counts.sum(axis=0)>0).sum()));unseen.append(int((counts.sum(axis=0)[x[te]]==0).sum()))
            f=counts+4/s;f/=f.sum(axis=1)[:,None];p.append(f[1,x[te]]/(f[0,x[te]]+f[1,x[te]]))
        # fixed TRAIN-only gating; each half estimates edge orientation
        halves=[tr&(T<stamp(2018,7)),tr&(T>=stamp(2018,7))]
        edge_counts=[np.array([np.bincount(X[2][hh&(y==q)],minlength=40) for q in (0,1)]) for hh in halves]
        prob=[]
        for c in edge_counts:
            f=c+4/40;f/=f.sum(axis=1)[:,None];prob.append(f[1]/f.sum(axis=0))
        supports.extend([int(((edge_counts[0].sum(axis=0)>=24)&(edge_counts[1].sum(axis=0)>=24)).sum())]*2)
        unseen.extend([0,0])
        dec=np.array(p)>.5; kk=X[2][te]
        agree=(prob[0][kk]>.5)==(prob[1][kk]>.5)
        supported=(edge_counts[0].sum(axis=0)[kk]>=24)&(edge_counts[1].sum(axis=0)[kk]>=24)
        orient=(prob[0][kk]>.5)==dec[2]
        p.extend([np.where(agree&supported&orient,p[2],p[0]),np.where(agree&supported&orient&(abs(prob[0][kk]-.5)>=.025)&(abs(prob[1][kk]-.5)>=.025),p[2],p[0])])
        d=np.array(p)>.5
        rng=np.random.default_rng(20261228+k);bi=((rng.integers(0,n,size=(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        def BA(v):return float((v[z==0].mean()+v[z==1].mean())/2)
        def delta(a,b):
            v=(a==z).astype(int)-(b==z).astype(int);yy=z[bi];vv=v[bi];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);ba=.5*((vv*(yy==0)).sum(axis=1)[ok]/n0[ok]+(vv*(yy==1)).sum(axis=1)[ok]/n1[ok]);return dict(delta=BA(v),lower=float(np.sort(ba)[int(.05*len(ba))]),repairs=int((v==1).sum()),harms=int((v==-1).sum()),flips=int((a!=b).sum()))
        out.append(dict(window=['2019AugSep','2019NovDec'][k],train=int(tr.sum()),n=n,closed=int(closed[te].sum()),durations=np.bincount(lengths[te],minlength=17).tolist(),classes=np.bincount(z,minlength=2).tolist(),results=[dict(name=name,ba=BA(d[i]==z),nll=float(-np.log(np.where(z==1,p[i],1-p[i])).mean()),support=supports[i],unseen=unseen[i],vsLAST=delta(d[i],d[0]),vsCLOCK=delta(d[i],d[1]),vsCOUNT=delta(d[i],d[3]),vsFIX8=delta(d[i],d[4]),vsLAG=delta(d[i],d[5]),vsEDGE=delta(d[i],d[2])) for i,name in enumerate(NAMES+['EDGE-STABLE24','EDGE-STABLE24-MARGIN'])]))
    return dict(fixtures=fx,hashes=HASHES,windows=out)
if __name__=='__main__':print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
