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
def sign(x):return int(x>0)-int(x<0)
def rank(a):return [sum(y<x for y in a) for x in a]
def area(x,y):return sum(x[i]*y[(i+1)%5]-x[(i+1)%5]*y[i] for i in range(5))
def triangles(x,y):return sum((x[i]-x[0])*(y[i+1]-y[0])-(x[i+1]-x[0])*(y[i]-y[0]) for i in range(1,4))
def assoc(x,y):return sign(sum(sign(x[j]-x[i])*sign(y[j]-y[i]) for i in range(5) for j in range(i+1,5)))
def emit(a,b):
    x=rank(a);y=rank(b);return assoc(x,y)+1,area(x,y)

NAMES=["LAST","COUNT-LAST","ASSOC","AREA","ABS-AREA","ASSOC-AREA","AREA-LAG"];SIZES=[2,10,6,6,6,18,6]
def key(a,b,c,d,l):
    s,h=emit(a,b);z=sign(h)+1;m=0 if h==0 else 1 if abs(h)<8 else 2
    g=sign(emit(c,d)[1])+1;co=sum(y>x for x,y in zip(a,a[1:]))
    return (l,5*l+co,3*l+s,3*l+z,3*l+m,9*l+3*s+z,3*l+g)
def fixture():
    fx=nonzero=0;joint=set()
    for q in product(range(3),repeat=10):
        a,b=q[:5],q[5:];s,h=emit(a,b);x,y=rank(a),rank(b)
        assert h==triangles(x,y) and h==emit(a[1:]+a[:1],b[1:]+b[:1])[1]
        assert emit(a[::-1],b[::-1])==(s,-h) and emit(b,a)[1]==-h
        assert emit(tuple(v*v+2 for v in a),tuple(3*v+7 for v in b))==(s,h)
        joint.add(3*s+sign(h)+1);nonzero+=h!=0;fx+=1
    assert (fx,nonzero,joint)==(59049,47510,set(range(9)))
    return dict(n=fx,nonzero=nonzero,joint=sorted(joint))

MODES=["FIXED","CUMUL","RECENT-FIXED","RECENT-ROLL"]
def sequence(x,z,tx,ty,s,mode,checks=True):
    from collections import deque
    recent=mode.startswith("RECENT")
    tx=tx[-720:] if recent else tx;ty=ty[-720:] if recent else ty
    queue=deque(zip(tx,ty))
    n=np.array([np.bincount(tx[ty==q],minlength=s) for q in (0,1)],dtype=np.int64)
    totals=n.sum(axis=1)
    p=[];recounts=0
    for i,(k,y) in enumerate(zip(x,z)):
        f=(n[:,k]+4/s)/(totals+4)
        p.append(f[1]/f.sum())
        if mode in ("CUMUL","RECENT-ROLL"):
            n[y,k]+=1;totals[y]+=1;queue.append((k,y))
            if recent:
                j,w=queue.popleft();n[w,j]-=1;totals[w]-=1
        if checks and i%97==0:
            qq=np.asarray(queue);re=np.array([np.bincount(qq[qq[:,1]==q,0],minlength=s) for q in (0,1)])
            assert np.array_equal(re,n) and np.array_equal(re.sum(axis=1),totals)
            recounts+=1
    return np.array(p),recounts
def run(roots):
    rows=read(roots);ts=sorted(rows);cc=[rows[t][0] for t in ts];vv=[rows[t][1] for t in ts]
    cases=[]
    for i in range(5,len(ts)-1):
        if ts[i+1]-ts[i-5]!=6*3600:continue
        k=key(cc[i-4:i+1],vv[i-4:i+1],cc[i-5:i],vv[i-5:i],int(cc[i]>cc[i-1]))
        assert all(0<=v<s for v,s in zip(k,SIZES))
        cases.append((ts[i+1],int(cc[i+1]>cc[i]),k))
    T=np.array([r[0] for r in cases]);y=np.array([r[1] for r in cases]);X=np.array([r[2] for r in cases]).T
    stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    tr=T<stamp(2019,1);out=[];recounts=prefixchecks=0
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=(T>=lo)&(T<hi);z=y[te];n=len(z);p={}
        for name,x,s in zip(NAMES,X,SIZES):
            for m in MODES:
                v,c=sequence(x[te],z,x[tr],y[tr],s,m);recounts+=c
                altered=z.copy();pivot=n//2;altered[pivot:]=1-altered[pivot:]
                v2,_=sequence(x[te],altered,x[tr],y[tr],s,m,False)
                assert np.array_equal(v[:pivot+1],v2[:pivot+1]);prefixchecks+=pivot+1
                p[(name,m)]=v
        d={k:v>.5 for k,v in p.items()}
        rng=np.random.default_rng(20261228+k);bi=((rng.integers(0,n,size=(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        yy=z[bi];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0)
        def BA(v):return float((v[z==0].mean()+v[z==1].mean())/2)
        def delta(a,b):
            v=(a==z).astype(int)-(b==z).astype(int);vv=v[bi];ba=.5*((vv*(yy==0)).sum(axis=1)[ok]/n0[ok]+(vv*(yy==1)).sum(axis=1)[ok]/n1[ok]);return dict(delta=BA(v),lower=float(np.sort(ba)[int(.05*len(ba))]),repairs=int((v==1).sum()),harms=int((v==-1).sum()),flips=int((a!=b).sum()))
        res=[]
        for (name,m),q in p.items():
            a=d[name,m];fixed="RECENT-FIXED" if m.startswith("RECENT") else "FIXED"
            res.append(dict(name=name,mode=m,ba=BA(a==z),nll=float(-np.log(np.where(z==1,q,1-q)).mean()),vsFixed=delta(a,d[name,fixed]),vsLAST=delta(a,d["LAST",m]),vsCOUNT=delta(a,d["COUNT-LAST",m]),vsGlobalLAST=delta(a,d["LAST","FIXED"])))
        out.append(dict(window=['2019AugSep','2019NovDec'][k],train=int(tr.sum()),n=n,classes=np.bincount(z,minlength=2).tolist(),results=res))
    return dict(recounts=recounts,prefix_checks=prefixchecks,hashes=HASHES,windows=out)
if __name__=='__main__':print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
