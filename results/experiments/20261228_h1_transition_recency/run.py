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
"2018-12":"a0cf4660c1a27fb54e7418bc72b32dcf226f91fee1b20d4af1e128a01bddfc15"}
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
NAMES=["LAST","STAY-AGE","FLIP-AGE","JOINT-AGE","COUNT","LAG-AGE"]
SIZES=[2,6,6,18,6,18]
def emit(a):
    ages=[len(a)]*4
    for i in range(len(a)-1,0,-1):
        j=2*a[i-1]+a[i]
        ages[j]=min(ages[j],len(a)-1-i)
    cmp=lambda x,y: 0 if x<y else 1 if x==y else 2
    return cmp(ages[0],ages[3]),cmp(ages[1],ages[2])
def key(a,b):
    s,f=emit(a);u,v=emit(b);l=a[-1];n=sum(a)
    return (l,3*l+s,3*l+f,9*l+3*s+f,3*l+(0 if 3*n<=16 else 1 if 3*n<=32 else 2),9*l+3*u+v)
def fixture():
    h=np.zeros((3,3),dtype=int)
    for a in product(range(2),repeat=16):
        s,f=emit(a);u,v=emit(tuple(1-x for x in a))
        assert u==2-s and v==2-f
        h[s,f]+=1
    assert h.sum()==65536 and np.array_equal(h,h[::-1,::-1])
    return {"n":int(h.sum()),"hist":h.tolist()}
def run(roots):
    fx=fixture();rows=read(roots);ts=sorted(rows);cc=[rows[t][0] for t in ts];dd=[int(y>x) for x,y in zip(cc,cc[1:])];cases=[]
    for i in range(17,len(ts)-1):
        if ts[i+1]-ts[i-17]!=18*3600:continue
        k=key(dd[i-16:i],dd[i-17:i-1]);assert all(0<=v<s for v,s in zip(k,SIZES))
        cases.append((ts[i+1],dd[i],k))
    T=np.array([r[0] for r in cases]);y=np.array([r[1] for r in cases]);X=np.array([r[2] for r in cases]).T
    stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    tr=T<stamp(2018,7);out=[]
    for k,(lo,hi) in enumerate([(stamp(2018,7),stamp(2018,10)),(stamp(2018,10),stamp(2019,1))]):
        te=(T>=lo)&(T<hi);z=y[te];n=len(z);p=[];supports=[];unseen=[]
        for x,s in zip(X,SIZES):
            counts=np.array([np.bincount(x[tr&(y==q)],minlength=s) for q in (0,1)])
            supports.append(int((counts.sum(axis=0)>0).sum()));unseen.append(int((counts.sum(axis=0)[x[te]]==0).sum()))
            f=counts+4/s;f/=f.sum(axis=1)[:,None];p.append(f[1,x[te]]/(f[0,x[te]]+f[1,x[te]]))
        d=np.array(p)>.5
        rng=np.random.default_rng(20261228+k);bi=((rng.integers(0,n,size=(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        def BA(v):return float((v[z==0].mean()+v[z==1].mean())/2)
        def delta(a,b):
            v=(a==z).astype(int)-(b==z).astype(int);yy=z[bi];vv=v[bi];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);ba=.5*((vv*(yy==0)).sum(axis=1)[ok]/n0[ok]+(vv*(yy==1)).sum(axis=1)[ok]/n1[ok]);return dict(delta=BA(v),lower=float(np.sort(ba)[int(.05*len(ba))]),repairs=int((v==1).sum()),harms=int((v==-1).sum()),flips=int((a!=b).sum()))
        out.append(dict(window=['2018Q3','2018Q4'][k],train=int(tr.sum()),n=n,classes=np.bincount(z,minlength=2).tolist(),results=[dict(name=name,ba=BA(d[i]==z),nll=float(-np.log(np.where(z==1,p[i],1-p[i])).mean()),support=supports[i],unseen=unseen[i],vsLAST=delta(d[i],d[0]),vsCOUNT=delta(d[i],d[4]),vsLAG=delta(d[i],d[5])) for i,name in enumerate(NAMES)]))
    return dict(fixtures=fx,hashes=HASHES,windows=out)
if __name__=='__main__':print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
