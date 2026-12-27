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

def features(s):
    hist=[[] for _ in range(16)];out={}
    buck=lambda a:0 if a<=4 else 1 if a<=16 else 2 if a<=64 else 3
    for t in range(3,len(s)):
        w=sum(int(s[t-3+j])<<(3-j) for j in range(4));h=hist[w];a=t-h[-1] if h else 1000;l=[i for i in h if i<=t-4];b=t-l[-1] if l else 1000;f=sum(i>=t-64 for i in h);z=int(s[t])
        out[t]=(w,z,buck(a),buck(b),0 if f<=1 else 1 if f<=4 else 2 if f<=8 else 3);h.append(t)
    return out
for j in range(1024):
    s=[(j>>i)&1 for i in range(10)];f=features(s)
    for t in range(3,10):
        assert f[t]==features(s[:t+1])[t]
        w=s[t-3:t+1];p=[i for i in range(3,t) if s[i-3:i+1]==w];n=[i for i in p if i<=t-4];buck=lambda a:0 if a<=4 else 1 if a<=16 else 2 if a<=64 else 3
        assert f[t][2:4]==(buck(t-p[-1] if p else 1000),buck(t-n[-1] if n else 1000))
def run(roots):
    rows=read(roots);ts=np.array(sorted(rows));c=np.array([rows[t] for t in ts]);edges=np.r_[0,np.flatnonzero(np.diff(ts)!=3600)+1,len(ts)];keys=[];ys=[];labels=[]
    for lo,hi in zip(edges[:-1],edges[1:]):
        s=(np.diff(c[lo:hi])>0).astype(int);f=features(s)
        for t in range(68,len(s)-1):
            w,z,a,b,h=f[t];keys.append([z,w,4*z+a,4*z+b,4*z+h,4*w+a,4*z+f[t-1][2]]);ys.append(s[t+1]);labels.append(ts[lo+t+2])
    x=np.array(keys);y=np.array(ys);tt=np.array(labels)
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=tt<stamp(2019,1);names=["LAST","WORD4","AGE","DISJOINT-AGE","FREQUENCY","WORD-AGE","LAG-AGE"];sizes=[2,16,8,8,8,64,8];ps=[]
    for j,k in enumerate(sizes):
        f=np.stack([np.bincount(x[tr&(y==a),j],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True);ps.append(f[1,x[:,j]]/(f[1,x[:,j]]+f[0,x[:,j]]))
    ps=np.array(ps);d=ps>.5;out=[]
    for j,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        sel=(tt>=lo)&(tt<hi);z=y[sel];ds=d[:,sel];pp=ps[:,sel];t=tt[sel];k=len(t);assert np.all(np.diff(t)==3600);rng=np.random.default_rng(20261227+j)
        ix=((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        def cmp(a,b):
            diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(z==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))
        out.append(dict(name=name,n=k,classes=[int((z==a).sum()) for a in (0,1)],age_vs_disjoint=int((x[sel,2]!=x[sel,3]).sum()),age_vs_lag=int((x[sel,2]!=x[sel,6]).sum()),results=[dict(name=a,ba=ba(ds[i]==z),support=int(len(set(x[tr,i]))),balanced_nll=ba(-np.log(np.where(z,pp[i],1-pp[i]))),vsLAST=cmp(ds[i],ds[0]),vsWORD=cmp(ds[i],ds[1]),vsFREQ=cmp(ds[i],ds[4]),vsLAG=cmp(ds[i],ds[6])) for i,a in enumerate(names)]))
    return dict(fixtures=7168,hashes=HASHES,segments=int(len(edges)-1),train=int(tr.sum()),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
