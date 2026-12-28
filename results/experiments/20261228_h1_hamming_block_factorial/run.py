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
            rows[t]=(lo,hi,c,v)
    return rows




def diffuse(f,d,lam,skip=0):
    a=f.copy()
    for j in range(d):
        if skip&(1<<j):continue
        bit=1<<j;i=np.arange(len(a));i=i[(i&bit)==0];x=a[i].copy();y=a[i|bit].copy();a[i]=x+lam*y;a[i|bit]=y+lam*x
    return a
def fixture():
    checks=0
    for d in range(1,7):
        n=1<<d;f=np.array([(i*7+3)%11 for i in range(n)],dtype=float)
        for lam in (.25,.5):
            for skip in (0,1<<(d-1)):
                a=diffuse(f,d,lam,skip)
                for i in range(n):
                    z=sum(v*lam**(i^j).bit_count() for j,v in enumerate(f) if ((i^j)&skip)==0)
                    assert abs(a[i]-z)<1e-10;checks+=1
    return checks

def run(roots):
    fixtures=fixture();rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);c=w[:,2];v=w[:,3];rg=np.log(w[:,1]/w[:,0]);r=np.r_[0,np.diff(np.log(c))];sg=np.r_[0,(np.diff(c)>0).astype(int)]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    idx=np.array([i for i in range(33,len(ts)-1) if ts[i+1]-ts[i-33]==34*3600]);tt=ts[idx+1];y=sg[idx+1];last=sg[idx]
    key=[];rev=[]
    for i in idx:
        s=sg[i-7:i];word=int(np.dot(s,2**np.arange(6,-1,-1)));rw=int(np.dot(s[::-1],2**np.arange(6,-1,-1)));cand=8*int(abs(r[i])>np.median(abs(r[i-32:i])))+4*int(v[i]>np.median(v[i-32:i]))+2*int(rg[i]>np.median(rg[i-32:i]))+int(c[i]>(w[i,0]+w[i,1])/2)
        key.append(16*(2*word+sg[i])+cand);rev.append(16*(2*rw+sg[i])+cand)
    key=np.array(key);rev=np.array(rev)
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600)
    names=["LAST","LOOKUP","HISTORY","CANDLE","BOTH-LOCK","BOTH","HISTORY-REV"];ps=[]
    for j in range(len(names)):
        k=2 if j==0 else 4096;x=last if j==0 else key
        fs=np.stack([np.bincount(x[tr][y[tr]==a],minlength=k)+4/k for a in range(2)])
        f=fs if j<2 else np.stack([diffuse(a,12,.5,31 if j in (2,6) else 4080 if j==3 else 16 if j==4 else 0) for a in fs]);f/=f.sum(axis=1,keepdims=True)
        p=f[1]/f.sum(axis=0);ps.append(p[rev if j==6 else x])
    ps=np.array(ps);ds=ps>.5;out=[]
    for j,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        sel=(tt>=lo)&(tt<hi);z=y[sel];dd=ds[:,sel];pp=ps[:,sel];t=tt[sel];k=len(t);assert np.all(np.diff(t)==3600)
        rng=np.random.default_rng(20261228+j);ix=((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        def cmp(a,b):
            diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];v=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((v*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(v*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==c)).sum()) for c in (0,1)],harms=[int(((diff==-1)&(z==c)).sum()) for c in (0,1)],flips=int((a!=b).sum()))

        out.append(dict(name=name,n=k,classes=[int((z==a).sum()) for a in (0,1)],support=int(len(set(key[tr]))),unseen=int((~np.isin(key[sel],key[tr])).sum()),results=[dict(name=n,ba=ba(dd[i]==z),raw=float((dd[i]==z).mean()),balanced_nll=ba(-np.log(np.where(z,pp[i],1-pp[i]))),vsLAST=cmp(dd[i],dd[0]),vsLOOKUP=cmp(dd[i],dd[1]),vsBothLock=cmp(dd[i],dd[4]),vsHistory=cmp(dd[i],dd[2]),vsCandle=cmp(dd[i],dd[3])) for i,n in enumerate(names)]))
    return dict(fixtures=fixtures,hashes=HASHES,train=int(len(tr)),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
