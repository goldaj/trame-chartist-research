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
                days.append(t);v.append([Fraction(row[k]) for k in ('close','high','low','open')])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object)

from itertools import product,combinations
def state(z,g):
    a,c,b=z[g];p=[z[i] for i in range(3) if i!=g]
    rank=sum(x[1]<c for x in p);lo=sum(x[2]<a for x in p);hi=sum(x[0]<b for x in p)
    assert 0<=lo<=rank<=hi<=2
    return rank,lo,hi,hi-lo
def fixture():
    w=[(a,c,b) for a,c,b in product(range(3),repeat=3) if a<=c<=b];n=0
    for z in product(w,repeat=3):
        for g in range(3):
            q=state(z,g);assert state(tuple(tuple(3*x+5 for x in v) for v in z),g)==q
            ll=[v[2] if i!=g else v[0] for i,v in enumerate(z)];hh=[v[0] if i!=g else v[2] for i,v in enumerate(z)]
            assert sum(ll[i]<ll[g] for i in range(3) if i!=g)==q[1] and sum(hh[i]<hh[g] for i in range(3) if i!=g)==q[2];n+=1
    k=0
    for pairs in product(list(product(range(-1,2),repeat=2)),repeat=3):
        op=[a for a,b in pairs];body=[(min(a,b),b,max(a,b)) for a,b in pairs];gap=[(min(0,a),a,max(0,a)) for a in op]
        for g in range(3):
            b=state(body,g);p=state(gap,g);assert p[1]==0 and p[2]==(2 if op[g]>0 else sum(op[i]<0 for i in range(3) if i!=g));k+=1
    return len(w)**3,n,9**3,k
def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])
def run(roots):
    fixtures=fixture();ts,d=read(roots);c=d[:,:,0];s=np.zeros((3,len(ts)),dtype=int);s[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    valid=np.array([t for t in range(5,len(ts)-1) if ts[t+1]-ts[t-5]==6*3600]);start=int(dt.datetime(2019,11,1,tzinfo=dt.timezone.utc).timestamp());tr=valid[ts[valid+1]<start];te=valid[ts[valid+1]>=start]
    assert len(tr)==len(te)==1458 and np.all(np.diff(ts[te+1])==3600)
    F=np.zeros((3,len(ts),3,4),dtype=int);checks=0;overlap=0;zero=0;vset=set(valid)
    for t in range(1,len(ts)):
        if ts[t]-ts[t-1]!=3600:continue
        full=[(d[i,t,2]/c[i,t-1]-1,c[i,t]/c[i,t-1]-1,d[i,t,1]/c[i,t-1]-1) for i in range(3)];op=[d[i,t,3]/c[i,t-1]-1 for i in range(3)];body=[(min(a,z[1]),z[1],max(a,z[1])) for a,z in zip(op,full)];gap=[(min(0,a),a,max(0,a)) for a in op]
        for g in range(3):
            f=state(full,g);b=state(body,g);p=state(gap,g);assert f[1]<=b[1]<=b[0]<=b[2]<=f[2] and p[1]==0 and p[2]==(2 if op[g]>0 else sum(op[i]<0 for i in range(3) if i!=g));F[g,t]=[f,b,p];checks+=1
        if t in vset:overlap+=max(z[0] for z in full)<=min(z[2] for z in full);zero+=all(z[0]<=0<=z[2] for z in full)
    rng=np.random.default_rng(20261228);nn=len(te);ix=((rng.integers(0,nn,(1000,math.ceil(nn/24),1))+np.arange(24))%nn).reshape(1000,-1)[:,:nn]
    out=[]
    for g,asset in enumerate(["BTC","LTC","ETH"]):
        peers=[j for j in range(3) if j!=g];own=s[g];cnt=3*own+s[peers].sum(axis=0);y=own[te+1];yt=own[tr+1]
        rank,fl,fh,fw=F[g,:,0].T;_,bl,bh,bw=F[g,:,1].T;opening,gl,gh,gw=F[g,:,2].T
        full=3*fl+fh;body=3*bl+bh;lag=np.roll(body,1);gap=3*gl+gh
        keys=[own,cnt,3*cnt+rank,3*cnt+opening,3*cnt+fl,3*cnt+fw,9*cnt+full,3*cnt+bl,3*cnt+bw,9*cnt+body,9*cnt+lag,9*cnt+gap]
        names=["LAST","COUNT","RANK","OPEN-RANK","FULL-LO","FULL-WIDTH","FULL-JOINT","BODY-LO","BODY-WIDTH","BODY-JOINT","BODY-LAG","GAP-JOINT"];sizes=[2,6,18,18,18,18,54,18,18,54,54,54]
        probs=np.array([fit(x[tr],yt,k)[x[te]] for x,k in zip(keys,sizes)]);dec=probs>.5
        def ba(a):return float((a[y==0].mean()+a[y==1].mean())/2)
        def cmp(a,b):
            diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(y==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(y==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))
        result=[dict(name=n,ba=ba(dec[j]==y),raw=float((dec[j]==y).mean()),support=int(len(set(keys[j][tr]))),balanced_nll=ba(-np.log(np.where(y,probs[j],1-probs[j]))),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1]),vsRANK=cmp(dec[j],dec[2]),vsFULL=cmp(dec[j],dec[6]),vsBODYLAG=cmp(dec[j],dec[10])) for j,n in enumerate(names)]
        out.append(dict(asset=asset,classes=[int((y==a).sum()) for a in (0,1)],full_width=np.bincount(fw[te],minlength=3).tolist(),body_width=np.bincount(bw[te],minlength=3).tolist(),gap_width=np.bincount(gw[te],minlength=3).tolist(),body_full_diff=int((body[te]!=full[te]).sum()),lag_diff=int((body[te]!=lag[te]).sum()),open_rank_diff=int((opening[te]!=rank[te]).sum()),results=result))
    return dict(fixtures=fixtures,hashes=H,train=len(tr),test=len(te),checks=checks,common_full_intersection=overlap,all_include_zero=zero,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
