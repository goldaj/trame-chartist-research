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
    def profile(x):
        f=np.bincount(x,minlength=8)+.5;return f/f.sum()
    def js(p,q):
        m=(p+q)/2;return float(.5*(np.sum(p*np.log(p/m))+np.sum(q*np.log(q/m))))
    po,pn=profile(cnt[o]),profile(cnt[n]);assert abs(po.sum()-1)<1e-12 and abs(pn.sum()-1)<1e-12 and js(po,po)==0 and abs(js(po,pn)-js(pn,po))<1e-12
    te=valid[ts[valid+1]>=stamp(2020,1)]
    validset=set(valid)
    old=priorfit(cnt[o],l[0,o+1],8)[cnt];new=priorfit(cnt[n],l[0,n+1],8)[cnt]
    last=priorfit(own[full],l[0,full+1],2)[own];f=priorfit(cnt[full],l[0,full+1],8)[cnt]
    router=np.zeros((4,len(ts)),int)-1
    for t in te:
        if not all(i in validset for i in range(t-29,t+1)):continue
        p=profile(cnt[t-29:t+1]);assert np.array_equal(cnt[t-29:t+1],4*l[0,t-29:t+1]+l[1:,t-29:t+1].sum(axis=0))
        router[0,t]=int(js(p,po)>js(p,pn));router[1,t]=int(np.sum(abs(p-po))>np.sum(abs(p-pn)));router[3,t]=1-router[0,t]
        if all(i in validset for i in range(t-59,t-29)):
            q=profile(cnt[t-59:t-29]);router[2,t]=int(js(q,po)>js(q,pn))
        else:
            router[:,t]=-1
    routed=[np.where(a==0,old,np.where(a==1,new,f)) for a in router]
    names=["LAST-FULL","COUNT-FULL","OLD","NEW","JS","L1","JS-LAG30","JS-SWAP"];dec=[last,f,old,new]+routed
    out=[]
    for j,(lo,hi) in enumerate([(2020,2022),(2020,2021),(2021,2022)]):
        te=valid[(ts[valid+1]>=stamp(lo,1))&(ts[valid+1]<stamp(hi,1))];y=l[0,te+1];edges=np.r_[0,np.flatnonzero(np.diff(ts[te+1])!=86400)+1,len(te)];rng=np.random.default_rng(20261227+j);parts=[]
        for b,z in zip(edges[:-1],edges[1:]):
            nn=z-b;a=(rng.integers(0,nn,(1000,math.ceil(nn/30),1))+np.arange(30)[None,None,:])%nn;parts.append(b+a.reshape(1000,-1)[:,:nn])
        ix=np.concatenate(parts,axis=1)
        def ba(x):return float(.5*(x[y==0].mean()+x[y==1].mean()))
        def cmp(a,b):
            diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(y==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(y==k)).sum()) for k in (0,1)])
        result=[dict(name=n,ba=ba(dec[i][te]==y),vsLAST=cmp(dec[i][te],dec[0][te]),vsFULL=cmp(dec[i][te],dec[1][te])) for i,n in enumerate(names)]
        choice=[dict(name=names[4+i],old=int((z[te]==0).sum()),new=int((z[te]==1).sum()),fallback=int((z[te]<0).sum()),switches=int((np.diff(z[te])!=0).sum())) for i,z in enumerate(router)]
        out.append(dict(lo=lo,hi=hi,n=len(te),classes=[int((y==k).sum()) for k in (0,1)],oracle=ba((old[te]==y)|(new[te]==y)),expert_disagreement=int((old[te]!=new[te]).sum()),choices=choice,results=result))
    return dict(fixtures="PASS",hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
