"""TRAME H1 alphabet transport. Arguments: four directories, frozen native 2018 Q1/2, Q3, Q4, 2019 months."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
import numpy as np
import datetime as dt, calendar, hashlib, json, math, sys
from pathlib import Path
from fractions import Fraction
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
MONTHS=["2019-08","2019-09","2019-11","2019-12"]
H={"BTC":{m:HASHES[m] for m in MONTHS},"LTC":dict(zip(MONTHS,["baa0f06a3a36976f0e9a54809f30460cffdabb6df4974d21bedb522cdaf9023b","36dd5d174dc1b58ecfbb657b2d7e559b5498fa2da63a094b5447e8d4e6306dac","0059645573760d4b0abf8f996dadfa2e7d61cc87d1a81cef239e3a6161a7dbd9","a50272c8e98d905d327b9ab5c9f705beb78b64285c8d2841f90f1192a8a49497"]))}
H["ETH"]={"2019-08":"abea507410fc259e2fbfdf2c792da56a288ecfbb27abd430458f37af6b98442d","2019-09":"f7fc2ce03792f4d4a1f565013f07eb3af05bbfabec669ebeeee9b119fe616d14","2019-11":"e69d3ed044f8995de15c22f639368c02715673b4d164487f0e21dce5a45d12a1","2019-12":"1556ea3774b4cf9c27a9e165e88af632a7888b9de514fcb0a591ded94cf89ccd"}
def read(roots):
    ts=[];vals=[]
    for i,asset in enumerate(["BTC","LTC","ETH"]):
        days=[];v=[]
        for m in MONTHS:
            y,mo=map(int,m.split("-"));raw=(Path(roots[i])/(m+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==H[asset][m];a=json.loads(raw)["data"];assert a["pair"]==asset+"/USD"
            start=int(dt.datetime(y,mo,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,mo)[1]*24;assert len(a["ohlc"])==n
            for j,row in enumerate(a["ohlc"]):
                t=int(row["timestamp"]);assert t==start+j*3600
                o,h,l,c,vol=[float(row[k]) for k in ("open","high","low","close","volume")];assert 0<l<=min(o,c)<=max(o,c)<=h and vol>=0 and all(map(math.isfinite,(o,h,l,c,vol)))
                days.append(t);v.append([Fraction(row['close']),vol])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object)
from itertools import product
for a,b in product((0,1),repeat=2):
    assert a+b==b+a and (a!=b)==(a+b==1)
def states(bits,swap):
    a=0;q=-1;r=0;L=0;out=[];words=[];closed=0
    for t,x in enumerate(bits):
        a+=1;hit=(a==4 or (a>=2 and ((q==x) if r==0 else(q!=x))))
        if hit:L=a;words.extend(bits[t-a+1:t+1]);a=0;r=1-x if swap else x;closed=t+1
        q=x;out.append((q,a,L,r,int(hit)))
    assert words==bits[:closed];return out
fixtures=0
for n in range(9):
    for k in range(2**n):
        w=[(k>>(n-1-i))&1 for i in range(n)]
        for swap in (0,1):
            a=states(w,swap)
            for t in range(n+1):assert states(w[:t],swap)==a[:t];fixtures+=1
from collections import Counter
cnt=Counter()
for pairs in product(range(4),repeat=2):
    u=sum(x//2 for x in pairs);c=sum(x%2 for x in pairs);b=sum(x==3 for x in pairs);cnt[u,c,b]+=1
ordered=sorted(cnt);idx={v:i for i,v in enumerate(ordered)};assert len(idx)==10 and sum(cnt.values())==16
pm=np.array([cnt[v]/16 for v in ordered]);binom=np.array([1,2,1])/4
priors=[np.ones(2)/2,np.tile(binom/2,2),np.tile(binom/2,2),np.tile(binom/2,2),np.tile(binom/4,4),np.tile(pm/2,2),np.ones(20)/20,np.tile(binom/2,2),np.ones(4)/4]
assert all(abs(x.sum()-1)<1e-12 and np.all(x>0) for x in priors)
def run(roots):
    ts,d=read(roots);c=d[:,:,0];v=d[:,:,1];l=np.zeros((3,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    edges=np.r_[0,np.flatnonzero(np.diff(ts)!=3600)+1,len(ts)]
    close=np.zeros_like(l);sw=np.zeros_like(l);phase=np.zeros(len(ts),int)
    for b,e in zip(edges[:-1],edges[1:]):
        l[:,b]=0;phase[b:e]=np.arange(e-b)%2
        for g in range(3):
            bits=l[g,b+1:e].tolist();close[g,b+1:e]=[x[4] for x in states(bits,0)];sw[g,b+1:e]=[x[4] for x in states(bits,1)]
    valid=np.array([t for t in range(8,len(ts)-1) if ts[t+1]-ts[t-8]==9*3600 and np.min(v[:,t-8:t+1])>0])
    start=int(dt.datetime(2019,11,1,tzinfo=dt.timezone.utc).timestamp());tr=valid[ts[valid+1]<start];te=valid[ts[valid+1]>=start]
    edges=np.r_[0,np.flatnonzero(np.diff(ts[te+1])!=3600)+1,len(te)]
    rng=np.random.default_rng(20261227)
    ix=np.concatenate([b+((rng.integers(0,e-b,size=(1000,math.ceil((e-b)/24)))[:,:,None]+np.arange(24))%(e-b)).reshape(1000,-1)[:,:e-b] for b,e in zip(edges[:-1],edges[1:])],axis=1)
    names=["LAST","COUNT","CLOSE","CLOSE-LAG","OWN-CLOSE","JOINT","JOINT-FLAT","SWAP-CLOSE","FIX2"];out=[]
    for g,asset in enumerate(["BTC","LTC","ETH"]):
        peers=[i for i in range(3) if i!=g];own=l[g];u=l[peers].sum(axis=0);h=close[peers].sum(axis=0);b=(l[peers]*close[peers]).sum(axis=0);joint=np.array([idx[int(a),int(c),int(k)] for a,c,k in zip(u,h,b)])
        keys=[own,3*own+u,3*own+h,3*own+np.roll(h,1),6*own+3*close[g]+h,10*own+joint,10*own+joint,3*own+sw[peers].sum(axis=0),2*own+phase]
        y=l[g,te+1];yt=l[g,tr+1]
        dec=[]
        for x,prior in zip(keys,priors):
            f=np.stack([np.bincount(x[tr][yt==a],minlength=len(prior))+4*prior for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
            dec.append((f[1,x[te]]>f[0,x[te]]).astype(int))
        def ba(x):return float(.5*(x[y==0].mean()+x[y==1].mean()))
        def cmp(a,b):
            diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0)
            bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),lower=float(np.sort(bb)[int(.05*len(bb))]),flips=int((a!=b).sum()),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()))
        results=[dict(name=n,ba=ba(dec[j]==y),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1]),vsJOINT=cmp(dec[j],dec[5])) for j,n in enumerate(names)]
        out.append(dict(asset=asset,train=len(tr),test=len(te),peerClosureCounts=np.bincount(h[te],minlength=3).tolist(),jointOccupiedTrain=len(set(keys[5][tr])),jointOccupiedTest=len(set(keys[5][te])),results=results))
    return dict(fixtures="PASS",fixtureCount=fixtures,hashes=H,segments=len(edges)-1,results=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

