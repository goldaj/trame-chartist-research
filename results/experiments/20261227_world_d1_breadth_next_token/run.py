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

def conv(p):
    z=np.array([1.])
    for q in p:z=np.convolve(z,[1-q,q])
    assert abs(z.sum()-1)<1e-12
    return z
assert np.allclose(conv([.5]*4),[1,4,6,4,1]/np.array(16))
def groupp(p):return np.stack([p[:,:2].sum(axis=1),p[:,2],p[:,3:].sum(axis=1)],axis=1)
assert np.allclose(groupp(np.array([conv([.5]*4)])).sum(axis=1),1)
def run(roots):
    ts,d,trim=read(roots);c=d[:,:,0];v=d[:,:,3];l=np.zeros((4,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    valid=np.array([t for t in range(10,len(ts)-1) if ts[t+1]-ts[t-10]==11*86400 and np.min(v[:,t-10:t+1])>0]);K=l.sum(axis=0);ident=np.array([8,4,2,1])@l;churn=(l!=np.roll(l,1,axis=1)).sum(axis=0)
    assert all(K[t]==l[:,t].sum() and ident[t]==np.array([8,4,2,1])@np.column_stack((l[:,t],1-l[:,t+1]))[:,0] for t in valid)
    keys=[np.zeros(len(ts),int),K,ident,5*np.roll(K,1)+K,5*K+churn,np.roll(K,1)];sizes=[1,5,16,25,25,5];names=["MARGINAL","CURRENT-K","IDENTITY","K-TRANS","CHURN","LAG-K","INDEP"];pri=np.array([1,4,6,4,1])*.25
    out=[];stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    for lo,hi in [(2019,2020),(2020,2022)]:
        start=stamp(lo,1);end=stamp(hi,1);tr=valid[ts[valid+1]<start];te=valid[(ts[valid+1]>=start)&(ts[valid+1]<end)];y=K[te+1];g=np.where(y<2,0,np.where(y==2,1,2))
        pred=[]
        for x,n in zip(keys,sizes):
            f=np.tile(pri,(n,1));np.add.at(f,(x[tr],K[tr+1]),1);f/=f.sum(axis=1,keepdims=True);pred.append(f[x[te]])
        ps=[]
        for i in range(4):
            x=l[i];f=np.full((2,2),2.);np.add.at(f,(x[tr],x[tr+1]),1);f/=f.sum(axis=1,keepdims=True);ps.append(f[x[te],1])
        pred.append(np.array([conv(p) for p in np.array(ps).T]))
        n=len(y);rng=np.random.default_rng(20261227+lo);ix=((rng.integers(0,n,(1000,math.ceil(n/30),1))+np.arange(30)[None,None,:])%n).reshape(1000,-1)[:,:n]
        ds=[p.argmax(axis=1) for p in pred];gps=[groupp(p) for p in pred];gs=[p.argmax(axis=1) for p in gps]
        def cmp(a,b,y):
            diff=(a==y).astype(int)-(b==y).astype(int);q=np.mean(diff[ix],axis=1);return dict(delta=float(diff.mean()),lower=float(np.sort(q)[int(.05*len(q))]))
        def metrics(p,a,y,k):
            assert np.allclose(p.sum(axis=1),1) and np.all(p>0)
            return dict(top1=float((a==y).mean()),ba=float(np.mean([(a[y==i]==i).mean() for i in range(k)])),nll=float(-np.log(p[np.arange(len(y)),y]).mean()))
        result=[]
        for j,name in enumerate(names):
            result.append(dict(name=name,count=metrics(pred[j],ds[j],y,5),group=metrics(gps[j],gs[j],g,3),vsMarginal=cmp(ds[j],ds[0],y),vsCurrent=cmp(ds[j],ds[1],y),groupVsMarginal=cmp(gs[j],gs[0],g)))
        out.append(dict(lo=lo,hi=hi,n=n,train=len(tr),classes=np.bincount(y,minlength=5).tolist(),groups=np.bincount(g,minlength=3).tolist(),results=result))
    return dict(fixtures="PASS",hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
