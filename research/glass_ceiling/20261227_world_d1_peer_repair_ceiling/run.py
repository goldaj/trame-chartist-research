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

def run(roots):
 ts,d,trim=read(roots);c=np.array(d[:,:,0],float);vol=np.array(d[:,:,3],float)
 l=(c[:,1:]>c[:,:-1]).astype(int);l=np.column_stack([np.zeros(4,dtype=int),l])
 valid=np.array([t for t in range(3,len(ts)-1) if np.min(vol[:,t-2:t+1])>0])
 out=[]
 for a,b,c0 in product([0,1],repeat=3):
  x=4*a+2*b+c0;assert x.bit_count()==a+b+c0
 names=["LAST","MAJ","COUNT","FULL","PAIR-01","PAIR-02","PAIR-12","LAG-FULL"];sizes=[2,4,8,16,8,8,8,16]
 for lo,hi in [(2019,2020),(2020,2022)]:
  start=int(dt.datetime(lo,1,1,tzinfo=dt.timezone.utc).timestamp());end=int(dt.datetime(hi,1,1,tzinfo=dt.timezone.utc).timestamp())
  tr=valid[ts[valid+1]<start];te=valid[(ts[valid+1]>=start)&(ts[valid+1]<end)]
  edges=np.r_[0,np.flatnonzero(np.diff(ts[te+1])!=86400)+1,len(te)];rng=np.random.default_rng(20261227+lo)
  parts=[]
  for b,z in zip(edges[:-1],edges[1:]):
   n=z-b;a=(rng.integers(0,n,(1000,math.ceil(n/30),1))+np.arange(30)[None,None,:])%n;parts.append(b+a.reshape(1000,-1)[:,:n])
  ix=np.concatenate(parts,axis=1)
  for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
   peers=[i for i in range(4) if i!=g];own=l[g];a,b,c0=l[peers];lag=np.roll(l[peers],2,axis=1);p=a+b+c0
   keys=np.stack([own,2*own+(p>=2),4*own+p,8*own+4*a+2*b+c0,4*own+2*a+b,4*own+2*a+c0,4*own+2*b+c0,8*own+4*lag[0]+2*lag[1]+lag[2]])
   y=l[g,te+1];yt=l[g,tr+1]
   def fit(x,z,k):
    f=np.stack([np.bincount(x[yt==a],minlength=k)+.5 for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return (f[1,z]>f[0,z]).astype(int)
   dec=[fit(keys[j,tr],keys[j,te],sz) for j,sz in enumerate(sizes)]
   def ba(x):return float(.5*(x[y==0].mean()+x[y==1].mean()))
   def cmp(a,b):
    diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0)
    bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
    return dict(delta=ba(diff),lower=float(np.sort(bb)[int(.05*len(bb))]),flips=int((a!=b).sum()),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()))

   def ceil(mask,models):
    yy=y[mask];correct=np.stack([(dec[j][mask]==yy) for j in models]);base=correct[0]
    assert np.bincount(yy,minlength=2).min()>0
    weight=np.where(yy==0,.5/(yy==0).sum(),.5/(yy==1).sum())
    baseBA=float(weight[base].sum());rep=(~base)&correct.any(axis=0);oracle=base|rep
    upper=float(weight[oracle].sum());target=.60
    remaining=max(0.,target-baseBA)
    poss=sorted(weight[rep],reverse=True)
    total=0.;need=None
    if remaining<=1e-12:need=0
    else:
     for i,w in enumerate(poss):
      total+=w
      if total>=remaining-1e-12:need=i+1;break
    return dict(n=len(yy),baseBA=baseBA,upper=upper,repairable=int(rep.sum()),uncovered=int(((~base)&~rep).sum()),required_repairs=need,reachable=upper>=target-1e-12)
   def one(mask):
    return dict(count=ceil(mask,[0,2]),full=ceil(mask,[0,3]),all=ceil(mask,list(range(8))))
   diag=one(np.ones(len(te),dtype=bool));years=[]
   for yr in range(lo,hi):
    st=int(dt.datetime(yr,1,1,tzinfo=dt.timezone.utc).timestamp());en=int(dt.datetime(yr+1,1,1,tzinfo=dt.timezone.utc).timestamp());mask=(ts[te+1]>=st)&(ts[te+1]<en);years.append(dict(year=yr,**one(mask)))
   masks=[(dec[j]!=dec[0])&(dec[j]==y) for j in range(1,len(dec))]
   union=np.any(np.stack(masks),axis=0);unique=[int((m&~np.any(np.stack([z for k,z in enumerate(masks) if k!=j]),axis=0)).sum()) for j,m in enumerate(masks)]
   assert int(union.sum())==diag["all"]["repairable"] and diag["count"]["upper"]<=diag["all"]["upper"]+1e-12
   diagnostic=dict(ceilings=diag,years=years,repair_unique=[dict(name=names[j+1],n=unique[j]) for j in range(len(masks))])

   out.append(dict(diagnostic=diagnostic,asset=asset,lo=lo,hi=hi,train=len(tr),test=len(te),peer_names=[["BTC","ETH","XRP","LTC"][q] for q in peers],results=[dict(name=n,ba=ba(dec[j]==y),vsLAST=cmp(dec[j],dec[0]),vsMAJ=cmp(dec[j],dec[1]),vsCOUNT=cmp(dec[j],dec[2]),vsLAG=cmp(dec[j],dec[7])) for j,n in enumerate(names)]))
 return dict(fixtures="PASS",trimmed=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),indent=2))
