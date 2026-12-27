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

def probabilities(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+.5 for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])
def priorfit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return (f[1]>f[0]).astype(int)
def realized(p,y):return -np.log(np.where(y,p,1-p))
assert realized(np.array([.9]),np.array([1]))[0]<realized(np.array([.9]),np.array([0]))[0]
def causal_fixture():
    s=np.array([[int((j+g)%3==0) for j in range(14)] for g in range(4)])
    table=np.linspace(.1,.9,256);t=10
    def fields(a):
        word=lambda z:sum(int(a[g,z-j])*(2**j) for j in range(8))
        out=[]
        for g in range(4):
            q=int(a[g,t]);p=table[word(t-1)];pl=table[word(t-2)]
            out.append((q,int((p>.5)!=q),float(-np.log(p if q else 1-p)),float(-np.log(pl if a[g,t-1] else 1-pl))))
        return out
    before=fields(s);s[:,t+1]=1-s[:,t+1];assert fields(s)==before
causal_fixture()
def run(roots):
    ts,d,trim=read(roots);c=d[:,:,0];v=d[:,:,3];l=np.zeros((4,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    word=np.zeros_like(l)
    for j in range(8):word+=np.roll(l,j,axis=1)*(2**j)
    valid=np.array([t for t in range(10,len(ts)-1) if ts[t+1]-ts[t-10]==11*86400 and np.min(v[:,t-10:t+1])>0]);out=[]
    names=["LAST","COUNT","PEER-ERR","PEER-SURP","LAG-SURP","JOINT","OWN-SURP","FULL-COUNT"];sizes=[2,8,8,8,8,32,4,8]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    for lo,hi,bound in [(2019,2020,stamp(2018,7)),(2020,2022,stamp(2019,1))]:
        start=stamp(lo,1);end=stamp(hi,1)
        pre=valid[ts[valid+1]<bound];tr=valid[(ts[valid+1]>=bound)&(ts[valid+1]<start)];full=valid[ts[valid+1]<start];te=valid[(ts[valid+1]>=start)&(ts[valid+1]<end)]
        assert ts[pre[-1]+1]<ts[tr[0]+1] and ts[tr[-1]+1]<ts[te[0]+1]
        loss=[];err=[];surp=[]
        for g in range(4):
            p=probabilities(word[g,pre],l[g,pre+1],256)[word[g]]
            assert np.all((p>0)&(p<1))
            lp=realized(np.roll(p,1),l[g]);er=(np.roll(p,1)>.5)!=l[g];assert np.allclose(lp[valid],realized(p[valid-1],l[g,valid]))
            high=(lp>np.median(lp[tr])).astype(int)
            loss.append(lp);err.append(er);surp.append(high)
        err=np.array(err);surp=np.array(surp)
        edges=np.r_[0,np.flatnonzero(np.diff(ts[te+1])!=86400)+1,len(te)];rng=np.random.default_rng(20261227+lo)
        parts=[]
        for b,z in zip(edges[:-1],edges[1:]):
            n=z-b;a=(rng.integers(0,n,(1000,math.ceil(n/30),1))+np.arange(30)[None,None,:])%n;parts.append(b+a.reshape(1000,-1)[:,:n])
        ix=np.concatenate(parts,axis=1)
        for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
            peers=[i for i in range(4) if i!=g];own=l[g];u=l[peers].sum(axis=0);h=surp[peers].sum(axis=0);e=err[peers].sum(axis=0);lag=np.roll(h,1)
            keys=[own,4*own+u,4*own+e,4*own+h,4*own+lag,16*own+4*u+h,2*own+surp[g],4*own+u]
            y=l[g,te+1];yt=l[g,tr+1]
            dec=[]
            for j,(x,k) in enumerate(zip(keys,sizes)):
                assert np.all((x[valid]>=0)&(x[valid]<k))
                inds=full if j==7 else tr;f=priorfit(x[inds],l[g,inds+1],k);dec.append(f[x[te]])
            def ba(x):return float(.5*(x[y==0].mean()+x[y==1].mean()))
            def cmp(a,b):
                diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0)
                bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
                return dict(delta=ba(diff),lower=float(np.sort(bb)[int(.05*len(bb))]),flips=int((a!=b).sum()),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()))
            results=[dict(name=n,ba=ba(dec[j]==y),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1]),vsFULL=cmp(dec[j],dec[7])) for j,n in enumerate(names)]
            out.append(dict(asset=asset,lo=lo,hi=hi,pre=len(pre),train=len(tr),full=len(full),test=len(te),discordErr=int((h[te]!=e[te]).sum()),discordLag=int((h[te]!=lag[te]).sum()),results=results))
    return dict(fixtures="PASS",hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))

