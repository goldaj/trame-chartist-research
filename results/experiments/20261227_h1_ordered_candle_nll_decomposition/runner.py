"""TRAME H1 alphabet transport. Arguments: four directories, frozen native 2018 Q1/2, Q3, Q4, 2019 months."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
import numpy as np
import datetime as dt, calendar, hashlib, json, math, sys
from pathlib import Path
from fractions import Fraction
from itertools import product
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
            rows[t]=tuple(Fraction(z[k]) for k in ('low','close','high'))
    return rows

V=np.array(list(product(range(3),repeat=3)));MASK=(V[:,0]<=V[:,1])&(V[:,1]<=V[:,2]);assert MASK.sum()==10
def key(w,a):
    d=[0 if x<a else 1 if x==a else 2 for x in w];k=9*d[0]+3*d[1]+d[2];assert MASK[k];return k
assert key((1,2,3),2)==5 and key((2,2,2),2)==13
for l in range(1,7):
    for c in range(l,7):
        for h in range(c,7):
            for a in range(1,7):
                assert key((l,c,h),a)==key((l*31,c*31,h*31),a*31)
def norm(a):return a/a.sum()
def prod_dist(c):
    m=[norm(np.bincount(V[:,j],weights=c,minlength=3)+.5) for j in range(3)]
    return np.prod(np.array([m[j][V[:,j]] for j in range(3)]),axis=0)
def joint(c):return norm(c+.5*MASK)
def run(roots):
    rows=read(roots);data=[]
    for t in sorted(rows):
        if t-3600 in rows and t+3600 in rows:
            x=key(rows[t],rows[t-3600][1]);y=key(rows[t+3600],rows[t][1]);data.append((t+3600,x,y))
    cut=int(dt.datetime(2019,1,1,tzinfo=dt.timezone.utc).timestamp());tr=np.array([x for x in data if x[0]<cut]);te=np.array([x for x in data if x[0]>=cut]);yt=tr[:,2];y=te[:,2];label=(V[y,1]==2).astype(int);labelt=(V[yt,1]==2).astype(int);prior=labelt.mean()
    root=np.bincount(yt,minlength=27);rp=prod_dist(root)
    table=[]
    for j in range(27):
        c=np.bincount(yt[tr[:,1]==j],minlength=27);p=prod_dist(c);table.append([rp,norm(rp*MASK),joint(root),p,norm(p*MASK),joint(c)])
    table=np.array(table);assert np.allclose(table.sum(axis=2),1) and np.all(table[:,[1,2,4,5]][:,:,~MASK]==0)
    pred=table[te[:,1]].transpose(1,0,2);idx=np.arange(len(y));nll=-np.log(pred[:,idx,y]);top=pred.argmax(axis=2);names=["PRODUCT-ROOT","MASK-ROOT","JOINT-ROOT","PRODUCT-CURRENT","MASK-CURRENT","JOINT-CURRENT"]
    x=(V[tr[:,1],1]==2).astype(int);e=(V[te[:,1],1]==2).astype(int);f=np.array([np.bincount(x[labelt==a],minlength=2)+.5 for a in [0,1]]);f/=f.sum(axis=1,keepdims=True)
    base=f[1,e]>f[0,e];dec=pred[:,:,V[:,1]==2].sum(axis=2)>prior
    groups=np.split(idx,np.where(np.diff(te[:,0])!=3600)[0]+1);assert len(groups)==2
    rng=np.random.default_rng(20261227);ix=np.concatenate([g[((rng.integers(0,len(g),size=(1000,math.ceil(len(g)/24)))[:,:,None]+np.arange(24))%len(g)).reshape(1000,-1)[:,:len(g)]] for g in groups],axis=1);yy=label[ix]
    def ba(x):return float((x[label==0].mean()+x[label==1].mean())/2)
    def cmp(a,b):
        d=(a==label).astype(int)-(b==label).astype(int);dt=d[ix];s0=((dt*(yy==0)).sum(axis=1)/(yy==0).sum(axis=1)+(dt*(yy==1)).sum(axis=1)/(yy==1).sum(axis=1))/2
        return dict(delta=ba(d),lower=float(np.sort(s0)[50]),flips=int((a!=b).sum()),repairs=int((d==1).sum()),harms=int((d==-1).sum()))
    result=[]
    for j,n in enumerate(names):
        b=0 if j<3 else 3;dn=nll[b]-nll[j]
        result.append(dict(name=n,top=float((top[j]==y).mean()),nll=float(nll[j].mean()),nll_gain_vs_product=float(dn.mean()),nll_gain_lower=float(np.sort(dn[ix].mean(axis=1))[50]),illegalMass=float(pred[j,:,~MASK].sum()/len(y)),illegalTop=int((~MASK[top[j]]).sum()),ba=ba(dec[j]==label),vsLAST=cmp(dec[j],base)))
    dprob=pred[:,:,V[:,1]==2].sum(axis=2);pdir=np.where(label[None,:]==1,dprob,1-dprob);dloss=-np.log(pdir);sloss=-np.log(pred[:,idx,y]/pdir);assert np.max(np.abs(nll-dloss-sloss))<1e-12
    attribution=[]
    for j in [1,2,4,5]:
        b=0 if j<3 else 3;g=[]
        for a in [nll,dloss,sloss]:
            d=a[b]-a[j];g.append(dict(mean=float(d.mean()),lower=float(np.sort(d[ix].mean(axis=1))[50])))
        assert abs(g[0]["mean"]-g[1]["mean"]-g[2]["mean"])<1e-12
        attribution.append(dict(arm=names[j],control=names[b],joint=g[0],direction=g[1],shape=g[2],shape_fraction=g[2]["mean"]/g[0]["mean"] if g[0]["mean"]>0 else None))
    return dict(fixtures="PASS",hashes=HASHES,train=len(tr),test=len(te),groups=list(map(len,groups)),legal=int(MASK.sum()),LAST=ba(base==label),results=result,attribution=attribution)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
