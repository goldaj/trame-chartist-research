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

def priorfit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return (f[1]>f[0]).astype(int)
def run(roots):
    ts,d,trim=read(roots);c=d[:,:,0];v=d[:,:,3];l=np.zeros((4,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    valid=np.array([t for t in range(10,len(ts)-1) if ts[t+1]-ts[t-10]==11*86400 and np.min(v[:,t-10:t+1])>0])
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    full=valid[ts[valid+1]<stamp(2020,1)];o=full[ts[full+1]<stamp(2019,1)];n=full[ts[full+1]>=stamp(2019,1)];k=min(len(o),len(n));assert k%2==0
    o=o[-k:];n=n[-k:]
    even=np.sort(np.r_[o[::2],n[::2]]);odd=np.sort(np.r_[o[1::2],n[1::2]])
    draw=np.sort(np.random.default_rng(20261227).choice(full,size=k,replace=False))
    assert len(set(even)&set(odd))==0 and set(even)|set(odd)==set(o)|set(n)
    assert all(len(q)==k and ts[q[-1]+1]<stamp(2020,1) for q in (o,n,even,odd,draw))
    own=l[0];cnt=4*own+l[1:].sum(axis=0)
    names=["LAST-FULL","COUNT-FULL","COUNT-OLD","COUNT-NEW","MIX-EVEN","MIX-ODD","RANDOM"];tr=[full,full,o,n,even,odd,draw];keys=[own]+[cnt]*6;sizes=[2]+[8]*6
    dec=np.array([priorfit(x[q],l[0,q+1],sz)[x] for x,q,sz in zip(keys,tr,sizes)])
    te=valid[ts[valid+1]>=stamp(2020,1)];y=l[0,te+1];x=cnt[te];d=dec[:,te]
    ref=json.loads(Path(sys.argv[7]).read_text());n0=int((y==0).sum());n1=int((y==1).sum());den=2*n0*n1;w=np.where(y==0,n1,n0)
    for i,v in enumerate(ref["scores"]):assert abs(int(np.sum(w*(d[i]==y)))/den-v["ba"])<1e-12
    month=np.array([(dt.datetime.fromtimestamp(int(t),tz=dt.timezone.utc).year-2020)*12+dt.datetime.fromtimestamp(int(t),tz=dt.timezone.utc).month-1 for t in ts[te+1]])
    k=8*month+x;allow=np.zeros((8,2),bool)
    ids=[np.flatnonzero(x==s) for s in range(8)]
    for s,i in enumerate(ids):
        if len(i):assert np.all(d[:,i]==d[:,i[0]][:,None]);allow[s,d[:,i[0]]]=True
        else:allow[s]=True
    def score(y,groups,n):
        n1s=np.bincount(groups,weights=y,minlength=n).astype(int);n0s=np.bincount(groups,minlength=n)-n1s
        a=np.where(allow[np.arange(n)%8,0],n0s*n1,-1);b=np.where(allow[np.arange(n)%8,1],n1s*n0,-1)
        return int(np.maximum(a,b).sum())
    static=score(y,x,8);monthly=score(y,k,192);obs=monthly-static
    assert abs(static/den-ref["oracleState"])<1e-12 and abs(monthly/den-ref["oracleStateMonth"])<1e-12
    counts=np.bincount(x,weights=y,minlength=8);out=[]
    for mode,seed in [("PERMUTE",20261227),("ROTATE",20261228)]:
        rng=np.random.default_rng(seed);vals=[]
        for _ in range(1000):
            q=y.copy()
            for i in ids:
                if len(i):q[i]=rng.permutation(y[i]) if mode=="PERMUTE" else np.roll(y[i],int(rng.integers(len(i))))
            assert int(q.sum())==n1 and np.array_equal(np.bincount(x,weights=q,minlength=8),counts) and score(q,x,8)==static
            v=score(q,k,192)-static;assert v>=0;vals.append(v)
        z=sorted(vals);out.append(dict(mode=mode,n=1000,median=(z[499]+z[500])/2/den,p95=z[950]/den,p=(1+sum(v>=obs for v in vals))/1001,ge=sum(v>=obs for v in vals)))
    return dict(fixtures="PASS",hashes=HASHES,n=len(y),static=static/den,monthly=monthly/den,gain=obs/den,reproduction="7 scores +2 plafonds",nulls=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:7]),sort_keys=True,indent=2))
