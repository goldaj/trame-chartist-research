"""Shared asset-relative grammar. Six input directories as in the world-leadership pilot."""
import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
import datetime as dt, json, calendar, hashlib, sys, math
from pathlib import Path
from fractions import Fraction
from itertools import product,combinations
HASHES=[
["bbbdafc4ed9c907508658897f0a8952d5a0ded98b2d6b5acd8b79ba49db981fe","ab042e9d8c852655ec208635db78b672100a3f78df446b8f7de083bac519d9ef","edaff15361d551c68b0d8b2cea1c60aff6605579378dab01f6456ded3a3c1cee","ff873b907b8c4d0866bbef1d04482c42eb9f1b55ee03a40b7bb642bca59bbafd"],
["2aa1f38e2566710a5e97f59df331fd7b1f00d55f59c422cc933b274abe3261e4","f4ada6dd9ca7b847d8b04ce91bb732572aef10b8bd14974fd3264ca7622488f2","08e90be96bc438f634979f93f6276078189d080108ab60b11a75519d65cb7014","7fd57a7236dda65f3d269c718cccd1158f97e48cf2b05efa5468e3c4aa77460c"],
["949b87768ec6823974f9eb16620488af3ecf25da7cf162ddf44db45ce0acb8b8","2dfe2c5fe5d91fce673348b5aba060e7c98749866103ab199003ca9c969cc6a2","a755baeda64476820f8197e69e46f7990bdda4008a48adbc825ac448305dbe56","ddb9fbfea386da265e129537ff7a6f9449321ac9e0a30dae44d2bde49569ffab"],
["e303e15323f565abdec36a3fed076f48fdb878e30498360d81b31a06f5d3f011","00f6e86a6daec6e3677dc9d2a682f9dbbf644615b71e16551bf431c4d6510c38","ce5bcd7e1f80b2dbc7567999f099527734331ea5995601e66899a89e43f28166","92c38c83d7b7cab7a5ef95d1efaa606298165d5192efdfc642e52782b570a951"]]
def read(roots):
    ts=[];vals=[];trim=[]
    for i,coin in enumerate(["BTC","ETH","XRP","LTC"]):
        days=[];v=[]
        for j,y in enumerate(range(2018,2022)):
            d=roots[2*i+(j>=2)] if i<2 else roots[i+2]
            raw=(Path(d)/f"{y}.json").read_bytes()
            assert hashlib.sha256(raw).hexdigest()==HASHES[i][j],(coin,y)
            a=json.loads(raw)["data"];assert a["pair"]==coin+"/USD"
            start=int(dt.datetime(y,1,1,tzinfo=dt.timezone.utc).timestamp());n=365+calendar.isleap(y);end=start+n*86400
            z=a["ohlc"];keep=[r for r in z if start<=int(r["timestamp"])<end];trim.append({"asset":coin,"year":y,"outside":len(z)-len(keep)})
            assert len(keep)==n
            for k,row in enumerate(keep):
                t=int(row["timestamp"]);assert t==start+k*86400
                o,h,l,c,vol=[float(row[k]) for k in ("open","high","low","close","volume")];assert 0<l<=min(o,c)<=max(o,c)<=h and vol>=0 and all(map(math.isfinite,(o,h,l,c,vol)))
                days.append(t);v.append([Fraction(row['close']),Fraction(row['high']),Fraction(row['low']),vol])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object),trim

def majority(xs):return int(sum(xs)>=2)
def local(c,h,l):return int(2*c>h+l)
def expand(z,t):
    p=sorted(z[t-20:t]);return int(2*z[t]>p[9]+p[10])
for b in product(range(2),repeat=3):
    from itertools import permutations
    assert all(majority(p)==majority(b) for p in permutations(b))
for l in range(1,7):
    for h in range(l,7):
        for c in range(l,h+1):
            assert local(c,h,l)==local(19*c,19*h,19*l)
z=[Fraction(i%7+1,i%3+1) for i in range(50)]
assert expand(z,22)==expand(z[:23]+[Fraction(999)]*27,22)==expand([x*31 for x in z],22)
def run(roots):
    ts,d,trim=read(roots);c=d[:,:,0];v=d[:,:,3]
    ret=np.zeros((4,len(ts)),dtype=int);ret[:,1:]=c[:,1:]>c[:,:-1]
    ranges=[[Fraction(0)]+[(d[g,t,1]-d[g,t,2])/c[g,t-1] for t in range(1,len(ts))] for g in range(4)]
    loc=np.array([[0 if t<21 else expand(ranges[g],t) for t in range(len(ts))] for g in range(4)])
    valid=[t for t in range(22,len(ts)-1) if np.min(v[:,t-21:t+1])>0]
    names=["LAST","OWN-RANGE","PEER-SIGN","PEER-RANGE","PEER-RANGE-LAG","PEER-BOTH","OWN-PEER-RANGE"]
    sz=[2,4,4,4,4,8,8];out=[]
    for lo,hi in [(2019,2020),(2020,2022)]:
        start=int(dt.datetime(lo,1,1,tzinfo=dt.timezone.utc).timestamp());end=int(dt.datetime(hi,1,1,tzinfo=dt.timezone.utc).timestamp())
        tr=np.array([t for t in valid if ts[t+1]<start]);te=np.array([t for t in valid if start<=ts[t+1]<end]);assert ts[tr[-1]+1]<ts[te[0]+1]
        rng=np.random.default_rng(20261227+lo);ix=((rng.integers(0,len(te),size=(1000,math.ceil(len(te)/30)))[:,:,None]+np.arange(30))%len(te)).reshape(1000,-1)[:,:len(te)]
        for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
            peers=[j for j in range(4) if j!=g];l=ret[g];m=loc[g];p=(ret[peers].sum(axis=0)>=2).astype(int);q=(loc[peers].sum(axis=0)>=2).astype(int);lag=np.roll(q,1)
            keys=np.stack([l,2*l+m,2*l+p,2*l+q,2*l+lag,4*l+2*p+q,4*l+2*m+q]);y=ret[g,te+1];yt=ret[g,tr+1]
            ds=[]
            for j,n in enumerate(sz):
                counts=np.stack([np.bincount(keys[j,tr][yt==k],minlength=n)+.5 for k in range(2)]);pfit=counts/counts.sum(axis=1,keepdims=True)
                ds.append((pfit[1,keys[j,te]]>pfit[0,keys[j,te]]).astype(int))
            def ba(x):
                return float(.5*(x[y==0].mean()+x[y==1].mean()))
            def cmp(a,b):
                diff=(a==y).astype(int)-(b==y).astype(int); yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0)
                bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
                return dict(delta=ba(diff),lower=float(np.sort(bb)[int(.05*len(bb))]),flips=int((a!=b).sum()),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()))
            results=[]
            for j,n in enumerate(names):
                results.append(dict(name=n,ba=ba(ds[j]==y),vsLAST=cmp(ds[j],ds[0]),vsPEERSIGN=cmp(ds[j],ds[2]),vsLAG=cmp(ds[j],ds[4])))
            out.append(dict(asset=asset,lo=lo,hi=hi,train=len(tr),test=len(te),peer_disagreement=int((p[te]!=q[te]).sum()),local_disagreement=int((l[te]!=m[te]).sum()),own_peer_range_disagreement=int((m[te]!=q[te]).sum()),results=results))
    return dict(fixtures="PASS",fixture_binary=8,trimmed=trim,excluded=len(ts)-23-len(valid),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),indent=2))
