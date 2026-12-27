"""TRAME H1 alphabet transport. Arguments: four directories, frozen native 2018 Q1/2, Q3, Q4, 2019 months."""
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
            rows[t]=c
    return rows
from bisect import bisect_left,bisect_right,insort
def pdiff(b,z):
    return (1+bisect_right(b[1],z))/(1+len(b[1]))-(1+len(b[0])-bisect_left(b[0],z))/(1+len(b[0]))
assert pdiff([[0,0],[0,0]],0)==0 and pdiff([[-1,-1],[1,1]],-2)<0 and pdiff([[-1,-1],[1,1]],2)>0
def run(roots):
    rows=read(roots);ts=np.array(sorted(rows));edges=np.r_[0,np.flatnonzero(np.diff(ts)!=3600)+1,len(ts)];examples=[]
    for b,e in zip(edges[:-1],edges[1:]):
        c=[rows[t] for t in ts[b:e]];s=[int(x>y) for x,y in zip(c[1:],c[:-1])]
        for t in range(7,len(s)-1):
            w=s[t-7:t+1];key=[w[-1],sum(w),sum(x*(2**j) for j,x in enumerate(reversed(w)))];examples.append((ts[b+t+2],s[t+1],key))
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    T=np.array([x[0] for x in examples]);Y=np.array([x[1] for x in examples]);K=np.array([x[2] for x in examples]);tr=T<stamp(2018,7)
    ca=(T>=stamp(2018,7))&(T<stamp(2018,10));te=T>=stamp(2018,10)
    assert T[tr].max()<T[ca].min() and T[ca].max()<T[te].min()
    names=["LAST","BAG","WORD"];sizes=[2,9,256];TE=K[te];Yt=Y[te];Tt=T[te];ar=[]
    for j,k in enumerate(sizes):
        f=np.stack([np.bincount(K[tr&(Y==a),j],minlength=k)+.5 for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
        s=np.log(f[1]/f[0]);ycal=Y[ca];z=s[K[ca,j]]
        fixed=[sorted(z[ycal==a].tolist()) for a in (0,1)];perm=[sorted(z[np.roll(ycal,-137)==a].tolist()) for a in (0,1)];online=[x.copy() for x in fixed]
        for b in (fixed,perm):assert np.all(np.diff([pdiff(b,x) for x in sorted(s)])>=-1e-12)
        d=[[],[],[],[]]
        for i,k0 in enumerate(TE[:,j]):
            x=s[k0];assert sum(map(len,online))==len(z)+i
            d[0].append(int(x>0));d[1].append(int(pdiff(fixed,x)>0));d[2].append(int(pdiff(online,x)>0));d[3].append(int(pdiff(perm,x)>0))
            insort(online[Yt[i]],x)
        ar.append(np.array(d))
    windows=[]
    for index,(lo,hi,name) in enumerate([(stamp(2018,10),stamp(2019,1),"2018Q4"),(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        sel=np.flatnonzero((Tt>=lo)&(Tt<hi));y=Yt[sel];tt=Tt[sel];edges=np.r_[0,np.flatnonzero(np.diff(tt)!=3600)+1,len(sel)];rng=np.random.default_rng(20261227+index)
        ix=np.concatenate([b+((rng.integers(0,e-b,size=(1000,math.ceil((e-b)/24)))[:,:,None]+np.arange(24))%(e-b)).reshape(1000,-1)[:,:e-b] for b,e in zip(edges[:-1],edges[1:])],axis=1)
        def ba(x):return float(.5*(x[y==0].mean()+x[y==1].mean()))
        def cmp(a,b):
            diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0)
            bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),lower=float(np.sort(bb)[int(.05*len(bb))]),flips=int((a!=b).sum()),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()))
        result=[]
        for j,g in enumerate(names):
            for m,method in enumerate(["RAW","RANK-FIX","RANK-ONLINE","RANK-PERM"]):
                a=ar[j][m,sel];result.append(dict(name=g+"-"+method,ba=ba(a==y),vsRAW=cmp(a,ar[j][0,sel]),vsLAST=cmp(a,ar[0][0,sel]),vsFIX=cmp(a,ar[j][1,sel])))
        windows.append(dict(name=name,n=len(sel),results=result))
    return dict(fixtures="PASS",hashes=HASHES,train=int(tr.sum()),cal=int(ca.sum()),test=int(te.sum()),windows=windows)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

