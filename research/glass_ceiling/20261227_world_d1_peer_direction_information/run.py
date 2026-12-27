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
                days.append(t);v.append([Fraction(row['close']),h,l,vol])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object),trim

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
 ts,d,trim=read(roots);c=np.array(d[:,:,0],float);vol=np.array(d[:,:,3],float)
 l=(c[:,1:]>c[:,:-1]).astype(int);l=np.column_stack([np.zeros(4,dtype=int),l])
 valid=np.array([t for t in range(3,len(ts)-1) if np.min(vol[:,t-2:t+1])>0])
 out=[]
 # Deterministic fixture pair vs count reduction, majority vs count.
 for a,b,c0 in product([0,1],repeat=3):
  x=4*a+2*b+c0;assert (x.bit_count()==a+b+c0) and int(x.bit_count()>=2)==int(a+b+c0>=2)
 for lo,hi in [(2019,2020),(2020,2022)]:
  start=int(dt.datetime(lo,1,1,tzinfo=dt.timezone.utc).timestamp());end=int(dt.datetime(hi,1,1,tzinfo=dt.timezone.utc).timestamp())
  te=valid[(ts[valid+1]>=start)&(ts[valid+1]<end)]
  edges=np.r_[0,np.flatnonzero(np.diff(ts[te+1])!=86400)+1,len(te)]
  for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
   peers=[i for i in range(4) if i!=g];own=l[g,te];a,b,c0=l[peers][:,te];lag=l[peers][:,te-2];y=l[g,te+1];p=a+b+c0
   keys=[2*own+(p>=2),4*own+p,8*own+4*a+2*b+c0,4*own+2*a+b,4*own+2*a+c0,4*own+2*b+c0,8*own+4*lag[0]+2*lag[1]+lag[2]]
   names=["MAJ","COUNT","FULL","PAIR-01","PAIR-02","PAIR-12","LAG-FULL"];sizes=[4,8,16,8,8,8,16]
   rng=np.random.default_rng(20261227+lo*431+g*97)
   groups=[np.arange(b,z)[own[b:z]==s] for b,z in zip(edges[:-1],edges[1:]) for s in [0,1]]
   groups=[x for x in groups if len(x)>0]
   assert sorted(np.concatenate(groups).tolist())==list(range(len(te)))
   results=[]
   for name,k,n in zip(names,keys,sizes):
    obs=info(k,y,n);perm=[];rot=[]
    for i in range(200):
     a=k.copy();b=k.copy()
     for ix in groups:
      a[ix]=rng.permutation(k[ix]);b[ix]=np.roll(k[ix],rng.integers(0,len(ix)))
      assert np.array_equal(np.sort(a[ix]),np.sort(k[ix])) and np.array_equal(np.sort(b[ix]),np.sort(k[ix]))
     perm.append(info(a,y,n)["I"]);rot.append(info(b,y,n)["I"])
    results.append(dict(name=name,observed=obs,perm95=float(np.sort(perm)[189]),rotation95=float(np.sort(rot)[189])))
   full=results[2]["observed"]["I"];assert full+1e-10>=max(x["observed"]["I"] for x in results[:6])
   out.append(dict(asset=asset,lo=lo,hi=hi,test=len(te),peer_names=[["BTC","ETH","XRP","LTC"][q] for q in peers],unique_last=[full-results[i]["observed"]["I"] for i in [5,4,3]],results=results))
 return dict(fixtures="PASS",trimmed=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),indent=2))
