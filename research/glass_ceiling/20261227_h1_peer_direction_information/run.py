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
def info(key,y,n):
 ct=np.stack([np.bincount(key[y==a],minlength=n) for a in range(2)]).astype(float);ct/=2*np.bincount(y,minlength=2)[:,None]
 per=n//2;I=0.;coarse=0.;fine=float(ct.max(axis=0).sum())
 for z in range(2):
  sub=ct[:,z*per:(z+1)*per];pz=sub.sum(axis=1);m=pz.sum();coarse+=pz.max()
  for j in range(per):
   px=sub[:,j];w=px.sum()
   if w>0:
    for k in range(2):
     if px[k]>0:I+=px[k]*math.log(px[k]*m/(w*pz[k]))
 gain=fine-coarse;assert I>=-1e-12 and gain>=-1e-12 and gain<=math.sqrt(max(0,I)/2)+1e-10
 return dict(I=I,coarseBA=coarse,fineBA=fine,gain=gain)
def run(roots):
    ts,d=read(roots);c=d[:,:,0];v=d[:,:,1];s=np.zeros((3,len(ts)),dtype=int);s[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    valid=[t for t in range(2,len(ts)-1) if ts[t+1]-ts[t-2]==3*3600 and np.min(v[:,t-2:t+1])>0]
    start=int(dt.datetime(2019,11,1,tzinfo=dt.timezone.utc).timestamp());tr=np.array([t for t in valid if ts[t+1]<start]);te=np.array([t for t in valid if ts[t+1]>=start]);assert ts[tr[-1]+1]<ts[te[0]+1]
    names=["LAST","P1","P2","BOTH","COUNT","LAG","DISCORD"];sizes=[2,4,4,8,6,6,4];out=[]
    groups=[np.where(np.array([dt.datetime.fromtimestamp(int(ts[t+1]),tz=dt.timezone.utc).month for t in te])==m)[0] for m in (11,12)]
    rng=np.random.default_rng(20261227);ix=np.concatenate([g[((rng.integers(0,len(g),size=(1000,math.ceil(len(g)/24)))[:,:,None]+np.arange(24))%len(g)).reshape(1000,-1)[:,:len(g)]] for g in groups],axis=1)
    for g,asset in enumerate(["BTC","LTC","ETH"]):
        peers=[j for j in range(3) if j!=g];own=s[g];a,b=s[peers];count=a+b;lag=np.roll(count,1)
        keys=np.stack([own,2*own+a,2*own+b,4*own+2*a+b,3*own+count,3*own+lag,2*own+(a!=b)]);y=s[g,te+1];yt=s[g,tr+1]
        def fit(x,e,yt,k):
            f=np.stack([np.bincount(x[yt==a],minlength=k)+.5 for a in range(2)]);f/=f.sum(axis=1,keepdims=True);return (f[1,e]>f[0,e]).astype(int)
        dec=[fit(keys[j,tr],keys[j,te],yt,sz) for j,sz in enumerate(sizes)]
        def ba(x):return float(.5*(x[y==0].mean()+x[y==1].mean()))
        def cmp(a,b):
            diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0)
            bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),lower=float(np.sort(bb)[int(.05*len(bb))]),flips=int((a!=b).sum()),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()))
        result=[dict(name=n,ba=ba(dec[j]==y),vsLAST=cmp(dec[j],dec[0]),vsLAG=cmp(dec[j],dec[5])) for j,n in enumerate(names)]

        drng=np.random.default_rng(20261227+g*97)
        gr=[group[own[te[group]]==z] for group in groups for z in [0,1]]
        gr=[x for x in gr if len(x)]
        assert sorted(np.concatenate(gr).tolist())==list(range(len(te)))
        diag=[]
        for j in range(1,len(names)):
            n=sizes[j];key=keys[j,te];obs=info(key,y,n);perm=[];rot=[]
            for _ in range(200):
                k=key.copy();z=key.copy()
                for ii in gr:
                    k[ii]=drng.permutation(key[ii]);z[ii]=np.roll(key[ii],drng.integers(0,len(ii)))
                    assert np.array_equal(np.sort(k[ii]),np.sort(key[ii])) and np.array_equal(np.sort(z[ii]),np.sort(key[ii]))
                perm.append(info(k,y,n)["I"]);rot.append(info(z,y,n)["I"])
            diag.append(dict(name=names[j],observed=obs,perm95=float(np.sort(perm)[189]),rotation95=float(np.sort(rot)[189])))
        I={x["name"]:x["observed"]["I"] for x in diag}
        assert I["BOTH"]+1e-10>=max(I["P1"],I["P2"],I["COUNT"],I["DISCORD"])

        out.append(dict(diagnostics=diag,asset=asset,peers=["BTC","LTC","ETH"][peers[0]]+"/"+["BTC","LTC","ETH"][peers[1]],discord=int((a[te]!=b[te]).sum()),lag_diff=int((count[te]!=lag[te]).sum()),results=result))
    return dict(fixtures="PASS",hashes=H,train=len(tr),test=len(te),groups=list(map(len,groups)),results=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
