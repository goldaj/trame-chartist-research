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
            rows[t]=tuple(int(v) for v in vals)
    return rows






from itertools import product
def sign(x):return int(x>0)-int(x<0)
def features(z,p):
    o,h,l,c=map(int,z);u=max(o,c);d=min(o,c)
    return (sign(c-p),sign(c-o),sign(h-u-d+l),sign(h*l-u*d))
def key(f,j):
    if j==0:return int(f[0]>0)
    w=3 if j>=5 else 2
    if j in (1,3,5,7):return 3*(f[0]+1)+f[w]+1
    return 9*(f[0]+1)+3*(f[1]+1)+f[w]+1
def fixtures():
    n=diff=0;legal=set()
    for l in range(1,6):
        for h in range(l,6):
            for o in range(l,h+1):
                for c in range(l,h+1):
                    for p in range(1,6):
                        f=features((o,h,l,c),p);g=features((60//o,60//l,60//h,60//c),60//p)
                        assert all(f[i]==-g[i] for i in (0,1,3))
                        assert key(f,6)+key(g,6)==26
                        n+=1;diff+=f[2]!=f[3];legal.add(key(f,6))
    assert (n,diff,len(legal))==(525,65,27)
    return n,diff,len(legal)
def run(roots):
    fixture=fixtures();rows=read(roots);ts=sorted(rows);stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    cases=[]
    for t in range(19,len(ts)-1):
        if ts[t+1]-ts[t-19]!=20*3600:continue
        z=rows[ts[t]];f=features(z,rows[ts[t-1]][3]);y=sign(rows[ts[t+1]][3]-z[3]);cases.append((ts[t+1],f,int(y>0),y==0))
    dates=np.array([x[0] for x in cases]);y=np.array([x[2] for x in cases]);zero=np.array([x[3] for x in cases]);tr=dates<stamp(2019,1)
    names=["LAST","WICK","JOINT","MIRROR-WICK","MIRROR-JOINT","LOG-WICK","LOG-JOINT","MIRROR-LOG-WICK","MIRROR-LOG-JOINT"]
    sizes=[2,9,27,9,27,9,27,9,27];X=np.array([[key(x[1],j) for x in cases] for j in range(9)])
    probs=[]
    for j,s in enumerate(sizes):
        counts=np.full((2,s),4/s)
        for t in np.flatnonzero(tr):
            counts[y[t],X[j,t]]+=1
            if j in (3,4,7,8):
                if zero[t]:counts[y[t],X[j,t]]+=1
                else:counts[1-y[t],key(tuple(-v for v in cases[t][1]),j)]+=1
        counts/=counts.sum(axis=1)[:,None]
        probs.append(counts[1]/counts.sum(axis=0))
    arms=[(n,j,j) for j,n in enumerate(names)]
    for j in (1,2,3,4):arms.extend([(names[j]+"→LOG",j,j+4),(names[j+4]+"→ABS",j+4,j)])
    out=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=(dates>=lo)&(dates<hi);z=y[te];n=len(z);d=np.array([probs[train][X[emit,te]]>.5 for _,train,emit in arms])
        rng=np.random.default_rng(20261228+k);bi=((rng.integers(0,n,size=(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        def BA(v):return float((v[z==0].mean()+v[z==1].mean())/2)
        def cmp(a,b):
            v=(a==z).astype(int)-(b==z).astype(int);yy=z[bi];vv=v[bi];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);ba=.5*((vv*(yy==0)).sum(axis=1)[ok]/n0[ok]+(vv*(yy==1)).sum(axis=1)[ok]/n1[ok])
            return dict(delta=BA(v),lower=float(np.sort(ba)[int(.05*len(ba))]),repairs=int((v==1).sum()),harms=int((v==-1).sum()),flips=int((a!=b).sum()))
        nd=int(sum(cases[t][1][2]!=cases[t][1][3] for t in np.flatnonzero(te)))
        results=[dict(name=name,ba=BA(d[i]==z),raw=float((d[i]==z).mean()),vsLAST=cmp(d[i],d[0]),vsTrain=cmp(d[i],d[a]),vsEmit=cmp(d[i],d[b])) for i,(name,a,b) in enumerate(arms)]
        assert all(r["vsTrain"]["flips"]<=nd for r in results[9:])
        assert round(results[0]["ba"]*100,3)==[55.058,56.932][k]
        out.append(dict(window=['2019AugSep','2019NovDec'][k],train=int(tr.sum()),n=n,classes=np.bincount(z,minlength=2).tolist(),testDifferent=nd,results=results))
    return dict(fixtures=fixture,trainDifferent=int(sum(cases[t][1][2]!=cases[t][1][3] for t in np.flatnonzero(tr))),hashes=HASHES,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
