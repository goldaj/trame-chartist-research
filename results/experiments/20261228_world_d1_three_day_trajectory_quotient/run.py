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


def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])






from itertools import combinations_with_replacement,permutations
TRIP=list(combinations_with_replacement(range(8),3));index={x:i for i,x in enumerate(TRIP)}
def keys(own,p):
    # own length 3, peers rows 3 paths length 3, newest first
    op=sum(int(v)*(1<<j) for j,v in enumerate(own));q=tuple(sorted(sum(int(v)*(1<<j) for j,v in enumerate(row)) for row in p))
    d=sum(int(v)*(4**j) for j,v in enumerate(np.sum(p,axis=0)))
    return 120*op+index[q],64*op+d
def fixture():
    orbit=np.zeros(960,dtype=int);day=np.zeros(512,dtype=int);checks=0
    for i in range(4096):
        w=np.array([(i>>j)&1 for j in range(12)]).reshape(4,3);q,d=keys(w[0],w[1:]);orbit[q]+=1;day[d]+=1
        for perm in permutations(range(3)):assert keys(w[0],w[1:][list(perm)])==(q,d);checks+=1
        p=w[1:].copy();p[:,1]=np.roll(p[:,1],1);p[:,2]=np.roll(p[:,2],2);assert keys(w[0],p)[1]==d;checks+=1
    assert np.count_nonzero(orbit)==960 and np.count_nonzero(day)==512 and sum(orbit)==4096 and sum(day)==4096
    return orbit,day,checks
def run(roots):
    orbit,day,checks=fixture();ts,d,trim=read(roots);c=d[:,:,0];l=np.zeros((4,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    valid=np.array([t for t in range(18,len(ts)-1) if ts[t+1]-ts[t-18]==19*86400]);out=[]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    for lo,hi in [(2019,2020),(2020,2022)]:
        tr=valid[ts[valid+1]<stamp(lo,1)];te=valid[(ts[valid+1]>=stamp(lo,1))&(ts[valid+1]<stamp(hi,1))]
        n=len(te);rng=np.random.default_rng(20261228+lo);ix=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
        for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
            peers=[i for i in range(4) if i!=g];own=l[g];cnt=4*own+l[peers].sum(axis=0);y=own[te+1];yt=own[tr+1]
            word=(l[[g,*peers]]*(2**np.arange(4))[:,None]).sum(axis=0);key=word+16*np.roll(word,1)+256*np.roll(word,2)
            q=np.zeros(len(ts),dtype=int);d0=q.copy();qr=q.copy()
            for t in range(2,len(ts)):
                p=l[peers][:,[t,t-1,t-2]];o=own[[t,t-1,t-2]];q[t],d0[t]=keys(o,p);wp=p.copy();wp[:,1]=np.roll(p[:,1],1);wp[:,2]=np.roll(p[:,2],2);qr[t],dd=keys(o,wp);assert dd==d0[t]
            names=["LAST","COUNT","ORDERED","TRAJ-EQ","TRAJ-ORBIT","DAY-EQ","DAY-ORBIT","TRAJ-ROT"]
            modes=[(own,own,np.ones(2)),(cnt,cnt,np.ones(8)),(key,key,np.ones(4096)),(q,q,np.ones(960)),(q,q,orbit),(d0,d0,np.ones(512)),(d0,d0,day),(q,qr,np.ones(960))]
            probs=[]
            for a,b,prior in modes:
                f=np.stack([np.bincount(a[tr][yt==z],minlength=len(prior))+4*prior/prior.sum() for z in range(2)]);f/=f.sum(axis=1,keepdims=True);p=f[1]/f.sum(axis=0);probs.append(p[b[te]])
            probs=np.array(probs);dec=probs>.5
            def ba(a):return float((a[y==0].mean()+a[y==1].mean())/2)
            def cmp(a,b):
                diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
                return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(y==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(y==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))
            result=[dict(name=nm,ba=ba(dec[j]==y),raw=float((dec[j]==y).mean()),balanced_nll=ba(-np.log(np.where(y,probs[j],1-probs[j]))),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1]),vsTRAJ=cmp(dec[j],dec[3]),vsDAY=cmp(dec[j],dec[5])) for j,nm in enumerate(names)]
            out.append(dict(asset=asset,lo=lo,hi=hi,train=len(tr),test=n,classes=np.bincount(y,minlength=2).tolist(),support=[int(len(set(a[tr]))) for a in (key,q,d0)],unseen=[int((~np.isin(a[te],a[tr])).sum()) for a in (key,q,d0)],trajectory_rot_distinct=int((q[te]!=qr[te]).sum()),results=result))
    return dict(fixtures=4096,checks=checks,orbit_hist={str(i):int((orbit==i).sum()) for i in (1,3,6)},hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
