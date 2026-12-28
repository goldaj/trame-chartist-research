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
                days.append(t);v.append([Fraction(row['close']),Fraction(row['high']),Fraction(row['low']),Fraction(row['open'])])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object),trim


def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])





def state(intervals,g):
    a,c,b=intervals[g];peers=[intervals[i] for i in range(4) if i!=g]
    rank=sum(x[1]<c for x in peers);lo=sum(x[2]<a for x in peers);hi=sum(x[0]<b for x in peers)
    mid=sum(x[0]+x[2]<a+b for x in peers)
    assert 0<=lo<=rank<=hi<=3 and lo<=mid<=hi
    return (rank,lo,hi,hi-lo,mid)
def fixture():
    w=[(a,c,b) for a,c,b in product(range(3),repeat=3) if a<=c<=b];n=0
    for z in product(w,repeat=4):
        for g in range(4):
            q=state(z,g);assert state(tuple(tuple(3*x+5 for x in v) for v in z),g)==q
            a,c,b=z[g];p=[v for i,v in enumerate(z) if i!=g];assert sum(v[2]<a for v in p)==q[1] and sum(v[0]<b for v in p)==q[2]
            # Extremal independent choices attain the rank bounds.
            lowchoice=[v[2] if i!=g else v[0] for i,v in enumerate(z)];highchoice=[v[0] if i!=g else v[2] for i,v in enumerate(z)]
            assert sum(lowchoice[i]<lowchoice[g] for i in range(4) if i!=g)==q[1]
            assert sum(highchoice[i]<highchoice[g] for i in range(4) if i!=g)==q[2]
            n+=1
    return len(w)**4,n

def endpoint_fixture():
    n=0;words=list(product(range(-1,2),repeat=4))
    for op in words:
        for cl in words:
            body=[(min(a,b),b,max(a,b)) for a,b in zip(op,cl)];gap=[(min(0,a),a,max(0,a)) for a in op]
            for g in range(4):
                z=state(body,g);q=state(gap,g)
                assert z[1]<=z[0]<=z[2] and q[1]==0 and q[1]<=q[0]<=q[2] # all gaps include zero
                n+=1
    return len(words)**2,n
def run(roots):
    fixtures=fixture();endpoint=endpoint_fixture();ts,d,trim=read(roots);c=d[:,:,0];l=np.zeros((4,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    F=np.zeros((4,len(ts),3,5),dtype=int)
    for t in range(1,len(ts)):
        full=[(d[i,t,2]/c[i,t-1]-1,c[i,t]/c[i,t-1]-1,d[i,t,1]/c[i,t-1]-1) for i in range(4)]
        op=[d[i,t,3]/c[i,t-1]-1 for i in range(4)]
        body=[(min(x[1],a),x[1],max(x[1],a)) for x,a in zip(full,op)];gap=[(min(0,a),a,max(0,a)) for a in op]
        for g in range(4):
            q=state(full,g);b=state(body,g);p=state(gap,g);assert q[1]<=b[1]<=b[0]<=b[2]<=q[2] and p[1]==0 and b[0]==q[0]
            F[g,t]=[q,b,p]
    valid=np.array([t for t in range(34,len(ts)-1) if ts[t+1]-ts[t-34]==35*86400]);out=[]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    for lo,hi in [(2019,2020),(2020,2022)]:
        tr=valid[ts[valid+1]<stamp(lo,1)];te=valid[(ts[valid+1]>=stamp(lo,1))&(ts[valid+1]<stamp(hi,1))]
        edges=np.r_[0,np.flatnonzero(np.diff(ts[te+1])!=86400)+1,len(te)];rng=np.random.default_rng(20261228+lo);parts=[]
        for b,q in zip(edges[:-1],edges[1:]):
            n=q-b;a=(rng.integers(0,n,(1000,math.ceil(n/30),1))+np.arange(30)[None,None,:])%n;parts.append(b+a.reshape(1000,-1)[:,:n])
        ix=np.concatenate(parts,axis=1)
        for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
            peers=[i for i in range(4) if i!=g];own=l[g];cnt=4*own+l[peers].sum(axis=0);y=own[te+1];yt=own[tr+1]
            rank,low,high,width,_=F[g,:,1].T;opening,gl,gh,gw,_=F[g,:,2].T;_,fl,fh,fw,_=F[g,:,0].T
            joint=4*low+high;lag=np.roll(joint,1);gap=4*gl+gh;full=4*fl+fh
            keys=[own,cnt,4*cnt+rank,4*cnt+opening,4*cnt+low,4*cnt+width,16*cnt+joint,16*cnt+lag,16*cnt+gap,16*cnt+full]
            names=["LAST","COUNT","RANK","OPEN-RANK","BODY-LO","BODY-WIDTH","BODY-JOINT","BODY-LAG","GAP-JOINT","FULL-JOINT"];sizes=[2,8,32,32,32,32,128,128,128,128]
            probs=np.array([fit(x[tr],yt,k)[x[te]] for x,k in zip(keys,sizes)]);dec=probs>.5
            def ba(a):return float((a[y==0].mean()+a[y==1].mean())/2)
            def cmp(a,b):
                diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
                return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(y==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(y==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))
            result=[dict(name=n,ba=ba(dec[j]==y),raw=float((dec[j]==y).mean()),support=int(len(set(keys[j][tr]))),balanced_nll=ba(-np.log(np.where(y,probs[j],1-probs[j]))),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1]),vsRANK=cmp(dec[j],dec[2]),vsBODYLAG=cmp(dec[j],dec[7]),vsFULL=cmp(dec[j],dec[9])) for j,n in enumerate(names)]
            out.append(dict(asset=asset,lo=lo,hi=hi,train=len(tr),test=len(te),classes=[int((y==a).sum()) for a in (0,1)],width_hist_body=np.bincount(width[te],minlength=4).tolist(),width_hist_gap=np.bincount(gw[te],minlength=4).tolist(),width_hist_full=np.bincount(fw[te],minlength=4).tolist(),body_vs_full=int((joint[te]!=full[te]).sum()),lag_diff=int((joint[te]!=lag[te]).sum()),open_rank_diff=int((opening[te]!=rank[te]).sum()),results=result))
    return dict(fixtures=fixtures,endpoint_fixtures=endpoint,hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
