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
















from itertools import product,combinations
from fractions import Fraction
NAMES=["LAST","COUNT","MARG","PAIR","TRIP","MP","FULL","LAST-MP","LAST-FULL","LAST-TRIP","LAST-ROT","LAST-LAG"]
SIZES=[2,18,9,9,9,81,729,162,1458,18,1458,1458]
def sign(x):return (x>0)-(x<0)
def raw(a,b):
    pairs=list(combinations(range(4),2));trips=list(combinations(range(4),3))
    sa=[sign(a[j]-a[i]) for i,j in pairs];sb=[sign(b[j]-b[i]) for i,j in pairs]
    pu=sum(x==y==1 for x,y in zip(sa,sb));pd=sum(x==y==-1 for x,y in zip(sa,sb))
    tu=sum(a[i]<a[j]<a[k] and b[i]<b[j]<b[k] for i,j,k in trips)
    td=sum(a[i]>a[j]>a[k] and b[i]>b[j]>b[k] for i,j,k in trips)
    return sum(sa),sum(sb),pu,pd,tu,td,sa.count(1),sa.count(-1),sb.count(1),sb.count(-1)
def enc(a,b):
    ma,mb,pu,pd,tu,td,*_=raw(a,b)
    m=3*(sign(ma)+1)+(sign(mb)+1);p=3*(sign(pu-pd)+1)+min(2,(pu+pd)//3);t=3*(sign(tu-td)+1)+(0 if tu+td==0 else 1 if tu+td<=2 else 2)
    return m,p,t,9*m+p,81*m+9*p+t
def feature(z,i):
    a=[int(z[k][0]>z[k-1][0]) for k in range(i-7,i+1)]
    def axes(j):
        s=z[j-3:j+1];return [Fraction(h-l,c) for c,h,l,o,v in s],[v for c,h,l,o,v in s]
    x,y=axes(i);m,p,t,mp,f=enc(x,y);rot=enc(x,y[1:]+y[:1])[-1];lag=enc(*axes(i-7))[-1];last=a[-1]
    return (last,9*last+sum(a),m,p,t,mp,f,81*last+mp,729*last+f,9*last+t,729*last+rot,729*last+lag)
def fixtures():
    groups={}
    for word in product(range(3),repeat=8):
        a,b=word[:4],word[4:];r=raw(a,b);m,p,t,mp,f=enc(a,b)
        assert 0<=m<9 and 0<=p<9 and 0<=t<9 and 0<=mp<81 and 0<=f<729
        assert r[4]+r[5]<=4 and r[2]+r[3]<=6
        key=(*r[:4],*r[6:]);groups.setdefault(key,set()).add(r[4:6])
    n=sum(len(v)>1 for v in groups.values());assert n>0
    assert raw([0,1,2,3],[0,1,2,3])[2:6]==(6,0,4,0)
    return 3**8+1,len(groups),n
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
    fixture,ng,multi=fixtures()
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
            results.append(dict(name=name,ba=float(ba(ok[j],y)),vsLAST=cmp(0),vsCOUNT=cmp(1),vsMP=cmp(5),vsLAST_MP=cmp(7),vsROT=cmp(10),vsLAG=cmp(11),trainStates=int(np.unique(K[tr,j]).size),testStates=int(np.unique(K[te,j]).size)))
        base=ok[0].astype(bool);cnt=base|ok[1].astype(bool);ohlcv=base|(ok[2:10]>0).any(axis=0);union=cnt|ohlcv
        o=[]
        for label,v in [('COUNT',cnt),('PARETO',ohlcv),('UNION',union)]:
            loo=[float(ba(v[day!=q],y[day!=q])) for q in np.unique(day)]
            o.append(dict(name=label,ba=float(ba(v,y)),repairs=int((v&~base).sum()),looMin=min(loo)))
        output.append(dict(window=['2019AugSep','2019NovDec'][k],n=n,results=results,oracles=o,newRepairs=int((union&~cnt).sum()),baseErrors=int((~base).sum()),tripletSupport=int((K[te,4]%3>0).sum()),fullNew=int((D[8,te]!=D[7,te]).sum())))
    return dict(prefix=fix,fixtures=fixture,groups=ng,multiGroups=multi,hashes=HASHES,train=int(tr.sum()),unused=int(unused.sum()),windows=output)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
