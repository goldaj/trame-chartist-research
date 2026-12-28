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
def sign(x):return int(x>0)-int(x<0)
def weight(ys,ps):
    n0=sum(y==0 for y in ys);n1=len(ys)-n0
    if n0==0 or n1==0:return 0
    a=sum(y==0 and p==0 for y,p in zip(ys,ps));b=sum(y==1 and p==1 for y,p in zip(ys,ps))
    return a*n1+b*n0-n0*n1
def tokens(own,peers,t,n):
    w=[weight(own[t-n+1:t+1],p[t-n:t]) for p in peers];v=[2*int(p[t])-1 for p in peers]
    z=sign(sum(a*b for a,b in zip(w,v)));r=sign(sum(a*b for a,b in zip(w[::-1],v)))
    k=max(range(len(peers)),key=lambda j:(abs(w[j]),-j));best=sign(w[k])*v[k]
    q=sign(sum(sign(a)*b for a,b in zip(w,v)))
    return z,r,best,q
def fixture():
    count=0
    for tup in product(range(2),repeat=8):
        y=tup[:4];p=tup[4:]
        w=weight(y,p);assert w==-weight(y,[1-x for x in p]);assert w==weight([1-x for x in y],[1-x for x in p]);count+=2
    for tup in product(range(2),repeat=9):
        own=list(tup[:3]);peers=[list(tup[3+3*j:6+3*j]) for j in range(2)]
        a=tokens(own,peers,2,2);assert a==tokens(own+[1],[p+[0] for p in peers],2,2)
        r=tokens([1-y for y in own],[[1-y for y in p]for p in peers],2,2);assert r==tuple(-x for x in a);count+=2
    return count
def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])
def run(roots):
    fixtures=fixture();ts,d=read(roots);c=d[:,:,0];s=np.zeros((3,len(ts)),dtype=int);s[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    valid=np.array([t for t in range(92,len(ts)-1) if ts[t+1]-ts[t-92]==93*3600]);full=np.array([t for t in range(5,len(ts)-1) if ts[t+1]-ts[t-5]==6*3600])
    start=int(dt.datetime(2019,11,1,tzinfo=dt.timezone.utc).timestamp());tr=valid[ts[valid+1]<start];te=valid[ts[valid+1]>=start];trf=full[ts[full+1]<start];assert ts[tr[-1]+1]<ts[te[0]+1] and np.all(np.diff(ts[te+1])==3600)
    rng=np.random.default_rng(20261228);nn=len(te);ix=((rng.integers(0,nn,(1000,math.ceil(nn/24),1))+np.arange(24))%nn).reshape(1000,-1)[:,:nn]
    out=[]
    for g,asset in enumerate(["BTC","LTC","ETH"]):
        peers=[j for j in range(3) if j!=g];own=s[g];cnt=3*own+s[peers].sum(axis=0);y=own[te+1];yt=own[tr+1]
        z=np.zeros((len(ts),8),dtype=int)
        for t in valid:
            a=tokens(own,s[peers],t,30);b=tokens(own,s[peers],t,90);old=tokens(own,s[peers],t-1,30)
            z[t]=a[:3]+(b[0],old[0],old[3],old[1],old[2])
        w30,r30,b30,w90,lag,signlag,rotlag,bestlag=z.T
        lagcount=np.roll(s[peers].sum(axis=0),1)
        keys=[own,cnt,cnt]+[3*cnt+a+1 for a in (w30,r30,b30,w90,lag,signlag,rotlag,bestlag)]+[3*cnt+lagcount]
        names=["LAST","COUNT-SHORT","COUNT-FULL","W30","ROT30","BEST30","W90","LAG30","SIGN-LAG","ROT-LAG","BEST-LAG","LAG-COUNT"];sizes=[2,6,6]+[18]*9
        probs=np.array([fit(x[trf],own[trf+1],k)[x[te]] if j==2 else fit(x[tr],yt,k)[x[te]] for j,(x,k) in enumerate(zip(keys,sizes))]);dec=probs>.5
        def ba(a):return float((a[y==0].mean()+a[y==1].mean())/2)
        def cmp(a,b):
            diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(y==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(y==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))
        result=[dict(name=n,ba=ba(dec[j]==y),raw=float((dec[j]==y).mean()),support=int(len(set(keys[j][tr]))),balanced_nll=ba(-np.log(np.where(y,probs[j],1-probs[j]))),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1]),vsFULL=cmp(dec[j],dec[2]),vsLAG=cmp(dec[j],dec[7]),vsSIGN=cmp(dec[j],dec[8]),vsW30=cmp(dec[j],dec[3])) for j,n in enumerate(names)]
        out.append(dict(asset=asset,classes=[int((y==a).sum()) for a in (0,1)],lag_differences=[int((lag[te]!=a[te]).sum()) for a in (w30,signlag,rotlag,bestlag)],results=result))
    return dict(fixtures=fixtures,hashes=H,train=len(tr),full_train=len(trf),test=len(te),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
