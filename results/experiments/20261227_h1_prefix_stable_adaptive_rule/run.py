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
def states(bits,mode):
    a=0;L=0;r=0;prev=-1;out=[];closed=0;words=[]
    for t,q in enumerate(bits):
        before=r;a+=1
        hit=(a==2 if mode==0 else a==4 if mode==1 else a==4 or (a>=2 and ((prev==q) if r==0 else (prev!=q))))
        if hit:
            L=a;words.extend(bits[t-a+1:t+1]);a=0;r=(1-q if mode==3 else q);closed=t+1
        else:assert r==before
        assert 0<=a<4 and L<=4
        out.append((q,a,L,r,int(hit)))
        prev=q
    assert words==bits[:closed]
    return out
fixtures=0
for n in range(9):
    for x in range(2**n):
        b=[(x>>(n-1-i))&1 for i in range(n)]
        for m in range(4):
            f=states(b,m)
            for t in range(n+1):
                assert states(b[:t],m)==f[:t];fixtures+=1
def key(x):q,a,L,r,_=x;return ((2*q+r)*4+a)*5+L
def run(roots):
    rows=read(roots);ts=np.array(sorted(rows));edges=np.r_[0,np.flatnonzero(np.diff(ts)!=3600)+1,len(ts)]
    examples=[]
    for b,e in zip(edges[:-1],edges[1:]):
        c=[rows[t] for t in ts[b:e]];s=[int(x>y) for x,y in zip(c[1:],c[:-1])]
        st=[states(s,m) for m in range(4)]
        for t in range(7,len(s)-1):
            f2,f4,d,sw=[v[t] for v in st];q,a,L,_,_=d
            examples.append((ts[b+t+2],s[t+1],(s[t],key(f2),key(f4),key(d),4*q+a,(4*q+a)*5+L,key(sw)),tuple(v[4] for v in [f2,f4,d,sw]),a))
    cut=int(dt.datetime(2019,1,1,tzinfo=dt.timezone.utc).timestamp())
    tr=[x for x in examples if x[0]<cut];te=[x for x in examples if x[0]>=cut];assert tr[-1][0]<te[0][0]
    kt=np.array([x[2] for x in tr]);ke=np.array([x[2] for x in te]);yt=np.array([x[1] for x in tr]);y=np.array([x[1] for x in te]);tt=np.array([x[0] for x in te])
    edges=np.r_[0,np.flatnonzero(np.diff(tt)!=3600)+1,len(te)];rng=np.random.default_rng(20261227)
    ix=np.concatenate([b+((rng.integers(0,e-b,size=(1000,math.ceil((e-b)/24)))[:,:,None]+np.arange(24))%(e-b)).reshape(1000,-1)[:,:e-b] for b,e in zip(edges[:-1],edges[1:])],axis=1)
    names=["LAST","FIX2-STATE","FIX4-STATE","DYN-STATE","DYN-AGE","DYN-LENGTH","SWAP-STATE"];sizes=[2,80,80,80,8,40,80]
    dec=[]
    for j,k in enumerate(sizes):
        f=np.stack([np.bincount(kt[yt==a,j],minlength=k)+.5 for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
        dec.append((f[1,ke[:,j]]>f[0,ke[:,j]]).astype(int))
    def ba(x):return float(.5*(x[y==0].mean()+x[y==1].mean()))
    def cmp(a,b):
        diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0)
        bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
        return dict(delta=ba(diff),lower=float(np.sort(bb)[int(.05*len(bb))]),flips=int((a!=b).sum()),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()))
    result=[dict(name=n,ba=ba(dec[j]==y),occupiedTrain=len(set(kt[:,j])),vsLAST=cmp(dec[j],dec[0]),vsAge=cmp(dec[j],dec[4])) for j,n in enumerate(names)]
    hits=np.array([x[3] for x in te]);return dict(fixtures="PASS",fixtureCount=fixtures,hashes=HASHES,train=len(tr),test=len(te),segments=len(edges)-1,boundaries=hits.sum(axis=0).tolist(),diffBoundaries=[int((hits[:,j]!=hits[:,2]).sum()) for j in (0,1,3)],age=np.bincount(np.array([x[4] for x in te]),minlength=4).tolist(),results=result)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

