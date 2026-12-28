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




def border(w,mode):
    for k in range(len(w)//2,1,-1):
        p=w[:k];suffix=w[-k:]
        ref=[-x for x in p] if mode=="anti" else p[::-1] if mode=="mirror" else p
        if suffix==ref:return k
    return 0
def parse(seq,mode,schedule=None):
    w=[];last=lastres=lastlen=0;out=[]
    for i,x in enumerate(seq):
        if mode=="delayed" and i==0:out.append((0,0,0,0,0,0));continue
        w.append(int(x));n=len(w);trig=n>=4 and border(w,mode)>0
        emit=n==4 if mode=="fixed" else bool(schedule[i-1][2]) if mode=="delayed" else n==8 or trig
        if emit:
            last=int(np.sign(sum(w)));lastres=border(w,"repeat");lastlen=n;w=[];n=0
        out.append((last,n,int(emit),int(emit and trig and mode!="fixed"),lastlen,lastres))
    return out
def all_modes(w):
    a=parse(w,"repeat");r=[a,*[parse(w,m) for m in ("mirror","anti","fixed")],parse(w,"delayed",a)]
    assert [(i,x[4]) for i,x in enumerate(r[4]) if x[2]]==[(i+1,x[4]) for i,x in enumerate(a[:-1]) if x[2]]
    return r
def fixture():
    fixtures=checks=0
    for w in product((-1,0,1),repeat=8):
        a=all_modes(w)
        for j in range(1,9):
            b=all_modes(w[:j])
            for i in range(5):assert a[i][:j]==b[i];checks+=1
        fixtures+=5
    return fixtures,checks
def run(roots):
    fixtures,checks=fixture();ts,d,trim=read(roots);c=d[:,:,0];l=np.zeros((4,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    r=np.zeros(c.shape,dtype=int);r[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)-(c[:,1:]<c[:,:-1]).astype(int)


    F=np.zeros((4,5,len(ts),6),dtype=int)
    for i in range(4):
        F[i,:,1:]=np.asarray(all_modes(r[i,1:]))
    valid=np.array([t for t in range(18,len(ts)-1) if ts[t+1]-ts[t-18]==19*86400]);out=[]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    for lo,hi in [(2019,2020),(2020,2022)]:
        tr=valid[ts[valid+1]<stamp(lo,1)];te=valid[(ts[valid+1]>=stamp(lo,1))&(ts[valid+1]<stamp(hi,1))]
        edges=np.r_[0,np.flatnonzero(np.diff(ts[te+1])!=86400)+1,len(te)];rng=np.random.default_rng(20261228+lo);parts=[]
        for b,q in zip(edges[:-1],edges[1:]):
            n=q-b;a=(rng.integers(0,n,(1000,math.ceil(n/30),1))+np.arange(30)[None,None,:])%n;parts.append(b+a.reshape(1000,-1)[:,:n])
        ix=np.concatenate(parts,axis=1)
        for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
            peers=[i for i in range(4) if i!=g];own=l[g];cnt=4*own+l[peers].sum(axis=0);y=own[te+1];yt=own[tr+1]



            p=F[peers];vote=p[:,:,:,0].sum(axis=0);a,b,c0,fix,delay=vote
            freshmask=p[:,0,:,1]<=1;age=freshmask.sum(axis=0);fresh=(p[:,0,:,0]*freshmask).sum(axis=0);lag=np.roll(fresh,1)
            assert np.array_equal(fresh,(p[::-1,0,:,0]*freshmask[::-1]).sum(axis=0))
            stale=np.roll(a,1)
            names=["LAST","COUNT","BORDER","MIRROR","ANTI","FIX4","CLOCK-LAG","TOKEN-LAG","FRESH","LAG-FRESH"];sizes=[2,8]+[56]*8
            keys=[own,cnt]+[7*cnt+v+3 for v in (a,b,c0,fix,delay,stale,fresh,lag)]
            probs=np.array([fit(x[tr],yt,s)[x[te]] for x,s in zip(keys,sizes)]);dec=probs>.5
            def ba(a):return float((a[y==0].mean()+a[y==1].mean())/2)
            def cmp(a,b):
                diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
                return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(y==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(y==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))


            result=[dict(name=n,ba=ba(dec[j]==y),raw=float((dec[j]==y).mean()),support=int(len(set(keys[j][tr]))),balanced_nll=ba(-np.log(np.where(y,probs[j],1-probs[j]))),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1]),vsMIRROR=cmp(dec[j],dec[3]),vsFIX=cmp(dec[j],dec[5]),vsCLOCK=cmp(dec[j],dec[6]),vsTOKEN=cmp(dec[j],dec[7]),vsLAG=cmp(dec[j],dec[9])) for j,n in enumerate(names)]
            out.append(dict(asset=asset,lo=lo,hi=hi,train=len(tr),test=len(te),classes=[int((y==a).sum()) for a in (0,1)],closures=p[:,:,te,2].sum(axis=(0,2)).tolist(),threshold_hits=p[:,:,te,3].sum(axis=(0,2)).tolist(),fresh_count=np.bincount(age[te],minlength=4).tolist(),fresh_vs_full=int((fresh[te]!=a[te]).sum()),fresh_vs_lag=int((fresh[te]!=lag[te]).sum()),border_vs_mirror=int((a[te]!=b[te]).sum()),border_vs_anti=int((a[te]!=c0[te]).sum()),border_vs_clock=int((a[te]!=delay[te]).sum()),clock_vs_token=int((delay[te]!=stale[te]).sum()),simultaneous_closures=np.bincount(p[:,0,te,2].sum(axis=0),minlength=4).tolist(),results=result))
    return dict(fixtures=fixtures,prefix_checks=checks,hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
