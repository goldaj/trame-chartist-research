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
def run(roots):
    ts,d=read(roots);c=d[:,:,0];v=d[:,:,1];l=np.zeros((3,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    valid=np.array([t for t in range(8,len(ts)-1) if ts[t+1]-ts[t-8]==9*3600 and np.min(v[:,t-8:t+1])>0]);K=l.sum(axis=0)
    start=int(dt.datetime(2019,11,1,tzinfo=dt.timezone.utc).timestamp());tr=valid[ts[valid+1]<start];te=valid[ts[valid+1]>=start]
    edges=np.r_[0,np.flatnonzero(np.diff(ts[te+1])!=3600)+1,len(te)];rng=np.random.default_rng(20261227)
    ix=np.concatenate([b+((rng.integers(0,e-b,size=(1000,math.ceil((e-b)/24)))[:,:,None]+np.arange(24))%(e-b)).reshape(1000,-1)[:,:e-b] for b,e in zip(edges[:-1],edges[1:])],axis=1)
    names=["LAST","COUNT","EXACT","K-EXCH","ATTR-GLOBAL","ATTR-OWN","COARSE-ATTR","LAG-ATTR"];out=[]
    for g,asset in enumerate(["BTC","LTC","ETH"]):
        peers=[i for i in range(3) if i!=g];own=l[g];X=3*own+l[peers].sum(axis=0);y=own[te+1]
        assert all(X[t]==3*l[g,t]+l[peers,t].sum() for t in valid)
        f=np.zeros((2,6,4));prior=(4/6)*np.array([1,2,1])/4
        for a in (0,1):f[a,:,a:a+3]=prior
        np.add.at(f,(own[tr+1],X[tr],K[tr+1]),1);assert np.all(f[1,:,0]==0) and np.all(f[0,:,-1]==0)
        f/=f.sum(axis=(1,2),keepdims=True)
        a=f.sum(axis=2);pcount=a[1]/a.sum(axis=0);al=a.reshape(2,2,3).sum(axis=2);plast=al[1]/al.sum(axis=0)
        pk=f.sum(axis=0);pk/=pk.sum(axis=1,keepdims=True)
        atx=f[1]/f.sum(axis=0);atg=f[1].sum(axis=0)/f.sum(axis=(0,1))
        fo=f.reshape(2,2,3,4).sum(axis=2);ato=fo[1]/fo.sum(axis=0)
        assert np.all(atx[:,0]==0) and np.all(atx[:,-1]==1) and np.allclose(pk.sum(axis=1),1)
        exact=(pk*atx).sum(axis=1);assert np.allclose(exact,pcount)
        coarse=np.zeros((4,4))
        for x in range(6):coarse[x//3+x%3]+=f[:,x,:].sum(axis=0)
        coarse/=coarse.sum(axis=1,keepdims=True)
        q=X[te];aown=own[te];pred=[plast[aown],pcount[q],exact[q],pk[q]@(np.arange(4)/3),pk[q]@atg,(pk[q]*ato[aown]).sum(axis=1),(coarse[K[te]]*ato[aown]).sum(axis=1),(pk[X[te-1]]*ato[aown]).sum(axis=1)]
        assert np.array_equal(pred[1]>.5,pred[2]>.5)
        dec=[p>.5 for p in pred]
        def ba(x):return float(.5*(x[y==0].mean()+x[y==1].mean()))
        def cmp(a,b):
            diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(y==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(y==k)).sum()) for k in (0,1)])
        result=[]
        for j,name in enumerate(names):
            p=pred[j];assert np.all((p>0)&(p<1));loss=-np.log(np.where(y,p,1-p));result.append(dict(name=name,ba=ba(dec[j]==y),balanced_nll=ba(loss),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1])))
        out.append(dict(asset=asset,n=len(te),train=len(tr),classes=[int((y==k).sum()) for k in (0,1)],max_exact_diff=float(np.max(abs(exact-pcount))),results=result))
    return dict(fixtures="PASS",hashes=H,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
