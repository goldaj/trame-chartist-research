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


def fixture():
    n=rot=0
    for u in product((0,1),repeat=3):
        for v in product((0,1),repeat=3):
            a=sum(i==j for i,j in zip(u,v));r=sum(i==j for i,j in zip(u,v[1:]+v[:1]))
            assert sum(v)==sum(v[1:]+v[:1])
            for p in ((0,1,2),(1,2,0),(2,0,1),(2,1,0),(1,0,2),(0,2,1)):
                assert sum(v[i] for i in p)==sum(v) and sum(u[i]==v[i] for i in p)==a
                n+=1
            rot+=a!=r
    return n,rot
def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])

def run(roots):
    ts,d,trim=read(roots);c=d[:,:,0];v=d[:,:,3];l=np.zeros((4,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    spectrum=np.zeros((4,len(ts),8),dtype=int)
    for k in range(1,9):spectrum[:,k:,k-1]=(c[:,k:]>c[:,:-k]).astype(int)
    valid=np.array([t for t in range(9,len(ts)-1) if ts[t+1]-ts[t-9]==10*86400 and np.min(v[:,t-9:t+1])>0]);out=[]
    n=0
    for a in product((0,1),repeat=8):
        x=np.array(a);r=np.r_[x[0],x[2:],x[1]];assert x.sum()==r.sum() and x[0]==r[0];n+=1
    fixtures=int(n)
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    for lo,hi in [(2019,2020),(2020,2022)]:
        tr=valid[ts[valid+1]<stamp(lo,1)];te=valid[(ts[valid+1]>=stamp(lo,1))&(ts[valid+1]<stamp(hi,1))]
        edges=np.r_[0,np.flatnonzero(np.diff(ts[te+1])!=86400)+1,len(te)];rng=np.random.default_rng(20261228+lo);parts=[]
        for b,q in zip(edges[:-1],edges[1:]):
            n=q-b;a=(rng.integers(0,n,(1000,math.ceil(n/30),1))+np.arange(30)[None,None,:])%n;parts.append(b+a.reshape(1000,-1)[:,:n])
        ix=np.concatenate(parts,axis=1)
        for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
            peers=[i for i in range(4) if i!=g];own=l[g];cnt=4*own+l[peers].sum(axis=0);y=own[te+1];yt=own[tr+1]

            maj=(spectrum[peers].sum(axis=0)>=2).astype(int);assert np.array_equal(maj[:,0],(l[peers].sum(axis=0)>=2).astype(int))
            total=maj.sum(axis=1);turn=(maj[:,1:]!=maj[:,:-1]).sum(axis=1)
            run=np.array([next((i for i in range(1,8) if q[i]!=q[0]),8) for q in maj])-1
            rmaj=np.concatenate((maj[:,:1],maj[:,2:],maj[:,1:2]),axis=1);rt=(rmaj[:,1:]!=rmaj[:,:-1]).sum(axis=1);rr=np.array([next((i for i in range(1,8) if q[i]!=q[0]),8) for q in rmaj])-1
            joint=64*cnt+8*turn+run;rotjoint=64*cnt+8*rt+rr;lagjoint=64*cnt+8*np.roll(turn,1)+np.roll(run,1)
            keys=[own,cnt,9*cnt+total,8*cnt+turn,8*cnt+run,joint,rotjoint,lagjoint]
            names=["LAST","COUNT","MAJ-COUNT","TURN","RUN","JOINT","ROT","LAG"];sizes=[2,8,72,64,64,512,512,512]
            probs=np.array([fit(x[tr],yt,s)[x[te]] for x,s in zip(keys,sizes)]);dec=probs>.5
            def ba(a):return float((a[y==0].mean()+a[y==1].mean())/2)
            def cmp(a,b):
                diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
                return dict(delta=ba(diff),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(y==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(y==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))

            result=[dict(name=n,ba=ba(dec[j]==y),support=int(len(set(keys[j][tr]))),balanced_nll=ba(-np.log(np.where(y,probs[j],1-probs[j]))),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1]),vsROT=cmp(dec[j],dec[6]),vsLAG=cmp(dec[j],dec[7])) for j,n in enumerate(names)]
            out.append(dict(asset=asset,lo=lo,hi=hi,train=len(tr),test=len(te),classes=[int((y==k).sum()) for k in (0,1)],joint_vs_lag=int((joint[te]!=lagjoint[te]).sum()),joint_vs_rot=int((joint[te]!=rotjoint[te]).sum()),results=result))
    return dict(fixtures=fixtures,hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
