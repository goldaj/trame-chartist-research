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
def read(roots):
    ts=[];vals=[]
    for i,asset in enumerate(["BTC","LTC"]):
        days=[];v=[]
        for m in MONTHS:
            y,mo=map(int,m.split("-"));raw=(Path(roots[i])/(m+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==H[asset][m];a=json.loads(raw)["data"];assert a["pair"]==asset+"/USD"
            start=int(dt.datetime(y,mo,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,mo)[1]*24;assert len(a["ohlc"])==n
            for j,row in enumerate(a["ohlc"]):
                t=int(row["timestamp"]);assert t==start+j*3600
                o,h,l,c,vol=[float(row[k]) for k in ("open","high","low","close","volume")];assert 0<l<=min(o,c)<=max(o,c)<=h and vol>=0 and all(map(math.isfinite,(o,h,l,c,vol)))
                days.append(t);v.append([Fraction(row['close']),Fraction(row['high']),Fraction(row['low']),vol])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object)
def loc(c,h,l):return int(2*c>h+l)
def run(roots):
    for l in range(1,7):
        for h in range(l,7):
            for c in range(l,h+1):assert loc(c,h,l)==loc(c*31,h*31,l*31)
    ts,d=read(roots);c=d[:,:,0];v=d[:,:,3];s=np.zeros((2,len(ts)),dtype=int);s[:,1:]=c[:,1:]>c[:,:-1];m=np.array([[loc(*d[g,t,:3]) for t in range(len(ts))] for g in range(2)])
    valid=[];missing=0
    for t in range(2,len(ts)-1):
        if ts[t+1]-ts[t-2]!=10800:continue
        if np.min(v[:,t-2:t+1])<=0:missing+=1;continue
        valid.append(t)
    cut=int(dt.datetime(2019,11,1,tzinfo=dt.timezone.utc).timestamp());tr=np.array([t for t in valid if ts[t+1]<cut]);te=np.array([t for t in valid if ts[t+1]>=cut]);assert ts[tr[-1]+1]<ts[te[0]+1]
    dates=ts[te+1]//86400;months=np.array([dt.datetime.fromtimestamp(int(ts[t+1]),tz=dt.timezone.utc).month for t in te])
    groups=[[np.where(dates==z)[0] for z in np.unique(dates[months==mo])] for mo in [11,12]]
    rng=np.random.default_rng(20261227);ix=[np.concatenate([a[k] for a in groups for k in rng.integers(0,len(a),size=len(a))]) for _ in range(1000)]
    names=["LAST","OWN-LOC","PEER-SIGN","PEER-LOC","PEER-LOC-LAG","PEER-BOTH","OWN-PEER-LOC"];size=[2,4,4,4,4,8,8];out=[]
    for g,asset in enumerate(["BTC","LTC"]):
        l=s[g];own=m[g];p=s[1-g];q=m[1-g];lag=np.roll(q,1);keys=np.stack([l,2*l+own,2*l+p,2*l+q,2*l+lag,4*l+2*p+q,4*l+2*own+q]);y=s[g,te+1];yt=s[g,tr+1]
        dec=[]
        for j,k in enumerate(size):
            f=np.array([np.bincount(keys[j,tr][yt==a],minlength=k)+.5 for a in (0,1)]);f/=f.sum(axis=1,keepdims=True);dec.append(f[1,keys[j,te]]>f[0,keys[j,te]])
        def ba(x,ii):return float((x[ii][y[ii]==0].mean()+x[ii][y[ii]==1].mean())/2)
        obs=np.arange(len(y))
        def cmp(a,b):
            dd=(a==y).astype(int)-(b==y).astype(int);bd=np.array([ba(dd,ii) for ii in ix if len(set(y[ii]))==2]);return dict(delta=ba(dd,obs),lower=float(np.sort(bd)[int(.05*len(bd))]),flips=int((a!=b).sum()),repairs=int((dd==1).sum()),harms=int((dd==-1).sum()))
        result=[dict(name=n,ba=ba(dec[j]==y,obs),vsLAST=cmp(dec[j],dec[0]),vsPEERSIGN=cmp(dec[j],dec[2]),vsLAG=cmp(dec[j],dec[4])) for j,n in enumerate(names)]
        out.append(dict(asset=asset,peer_disagreement=int((p[te]!=q[te]).sum()),local_disagreement=int((l[te]!=own[te]).sum()),results=result))
    return dict(fixtures="PASS",hashes=H,train=len(tr),test=len(te),excluded_volume=missing,utc_day_groups=list(map(len,groups)),assets=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
