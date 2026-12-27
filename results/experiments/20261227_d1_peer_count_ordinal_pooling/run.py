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

def pava(p,w,order):
 blocks=[]
 for k in order:
  blocks.append([w[k]*p[k],w[k],[k]])
  while len(blocks)>1 and blocks[-2][0]/blocks[-2][1]>blocks[-1][0]/blocks[-1][1]:
   b=blocks.pop();a=blocks.pop();blocks.append([a[0]+b[0],a[1]+b[1],a[2]+b[2]])
 q=np.zeros_like(p)
 for a,b,inds in blocks:q[inds]=a/b
 assert np.all(np.diff(q[list(order)])>=-1e-12)
 return q
assert np.allclose(pava(np.array([.2,.9,.3,.8]),np.ones(4),[0,1,2,3]),[.2,.6,.6,.8])
assert np.allclose(pava(np.array([.2,.9,.3,.8]),np.ones(4),[3,2,1,0]),[.55,.55,.55,.55])
def run(roots):
 ts,d,trim=read(roots);c=np.array(d[:,:,0],float);vol=np.array(d[:,:,3],float)
 l=(c[:,1:]>c[:,:-1]).astype(int);l=np.column_stack([np.zeros(4,dtype=int),l])
 valid=np.array([t for t in range(3,len(ts)-1) if np.min(vol[:,t-2:t+1])>0]);out=[]
 names=["LAST","COUNT","MONO-UP","MONO-DOWN","MONO-TRAIN","PERM-TRAIN"]
 for lo,hi in [(2019,2020),(2020,2022)]:
  start=int(dt.datetime(lo,1,1,tzinfo=dt.timezone.utc).timestamp());end=int(dt.datetime(hi,1,1,tzinfo=dt.timezone.utc).timestamp())
  tr=valid[ts[valid+1]<start];te=valid[(ts[valid+1]>=start)&(ts[valid+1]<end)]
  edges=np.r_[0,np.flatnonzero(np.diff(ts[te+1])!=86400)+1,len(te)];rng=np.random.default_rng(20261227+lo)
  parts=[]
  for b,z in zip(edges[:-1],edges[1:]):
   n=z-b;a=(rng.integers(0,n,(1000,math.ceil(n/30),1))+np.arange(30)[None,None,:])%n;parts.append(b+a.reshape(1000,-1)[:,:n])
  ix=np.concatenate(parts,axis=1)
  for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
   peers=[i for i in range(4) if i!=g];own=l[g];a,b,c0=l[peers];p=a+b+c0;key=4*own+p
   y=l[g,te+1];yt=l[g,tr+1]
   def probs(x,k):
    f=np.stack([np.bincount(x[yt==a],minlength=k)+.5 for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/f.sum(axis=0),f.sum(axis=0)
   q0,w0=probs(own[tr],2);q,w=probs(key[tr],8)
   def pool(order,rev):
    a=np.concatenate([pava(q[4*z:4*z+4],w[4*z:4*z+4],list(reversed(order)) if rev else order) for z in range(2)])
    return a
   def choose(order):
    r=[]
    for z in range(2):
     pz=q[4*z:4*z+4];wz=w[4*z:4*z+4]
     cand=[pava(pz,wz,o) for o in [order,list(reversed(order))]]
     score=[-np.sum(wz*(pz*np.log(v)+(1-pz)*np.log1p(-v))) for v in cand]
     r.extend(cand[int(score[1]<score[0])])
    return np.array(r)
   a=[q0[own[te]],q[key[te]],pool([0,1,2,3],False)[key[te]],pool([0,1,2,3],True)[key[te]],choose([0,1,2,3])[key[te]],choose([0,2,1,3])[key[te]]]
   dec=[(x>.5).astype(int) for x in a];loss=[-np.log(np.where(y,p,1-p)) for p in a]
   def ba(x):return float(.5*(x[y==0].mean()+x[y==1].mean()))
   def lower(diff):
    yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0)
    bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok]);return float(np.sort(bb)[int(.05*len(bb))])
   def cmp(a,b):
    diff=(a==y).astype(int)-(b==y).astype(int);return dict(delta=ba(diff),lower=lower(diff),flips=int((a!=b).sum()),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()))
   out.append(dict(asset=asset,lo=lo,hi=hi,train=len(tr),test=len(te),results=[dict(name=n,ba=ba(dec[j]==y),nll=ba(loss[j]),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1]),vsPERM=cmp(dec[j],dec[5]),nllGainVsCOUNT=ba(loss[1]-loss[j]),nllGainLower=lower(loss[1]-loss[j])) for j,n in enumerate(names)]))
 return dict(fixtures="PASS",trimmed=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),indent=2))
