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

def choose(pred,y,t,fallback):
    z=y[t-30:t];d=pred[:,t-30:t]
    if len(set(z))<2:return fallback
    v=.5*((d[:,z==0]==0).mean(axis=1)+(d[:,z==1]==1).mean(axis=1))
    return int(np.argmax(v))
def run(roots):
    yy=np.tile([0,1],25);pr=np.array([yy,1-yy,np.zeros_like(yy)])
    assert choose(pr,yy,30,1)==0
    assert choose(pr,np.zeros_like(yy),30,2)==2
    assert choose(np.vstack([yy,yy,yy]),yy,30,2)==0
    z=yy.copy();z[30:]=1-z[30:];q=pr.copy();q[:,30:]=1-q[:,30:];assert choose(q,z,30,1)==choose(pr,yy,30,1)
    ts,d,trim=read(roots);c=d[:,:,0];l=np.zeros((4,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    idx=np.arange(2,len(ts)-1);tt=ts[idx+1];cal=idx[tt<stamp(2018,7)];sel=idx[(tt>=stamp(2018,7))&(tt<stamp(2019,1))];assert np.all(np.diff(ts)==86400)
    out=[];names=["LAST","COUNT","PAIR1","PAIR2","PAIR3","VOTE","STATIC","ROLL30","AGREE30","ROUND"]
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        own=l[g];peers=[i for i in range(4) if i!=g];cnt=4*own+l[peers].sum(axis=0);y=own[1:];keys=[own,cnt]+[2*own+l[i] for i in peers];sizes=[2,8,4,4,4]
        p=np.array([fit(x[cal],y[cal],k)[x] for x,k in zip(keys,sizes)])
        d=(p[2:5]>.5);ys=y[sel];v=.5*((d[:,sel][:,ys==0]==0).mean(axis=1)+(d[:,sel][:,ys==1]==1).mean(axis=1));static=int(np.argmax(v))
        D=len(ts);selectors=np.full((3,D),static,dtype=int)
        for t in range(int(sel[-1])+1,D-1):
            selectors[0,t]=choose(d,y,t,static)
            agree=(l[peers,t-29:t+1]==own[t-29:t+1]).sum(axis=1);selectors[1,t]=int(np.argmax(agree))
            selectors[2,t]=int((ts[t]//86400)%3)
        p=np.vstack([p,p[2:5].mean(axis=0),p[2+static],*[p[2+q,np.arange(D)] for q in selectors]])
        for lo,hi in [(2019,2020),(2020,2022)]:
            te=idx[(tt>=stamp(lo,1))&(tt<stamp(hi,1))];z=y[te];pp=p[:,te];dec=pp>.5;N=len(te);gen=np.random.default_rng(20261228+lo);ix=((gen.integers(0,N,(1000,math.ceil(N/30),1))+np.arange(30)[None,None,:])%N).reshape(1000,-1)[:,:N]
            def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
            def cmp(a,b):
                diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
                return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(z==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))
            results=[dict(name=n,ba=ba(dec[j]==z),raw=float((dec[j]==z).mean()),balanced_nll=ba(-np.log(np.where(z,pp[j],1-pp[j]))),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1]),vsSTATIC=cmp(dec[j],dec[6])) for j,n in enumerate(names)]
            out.append(dict(asset=asset,lo=lo,hi=hi,n=N,classes=[int((z==a).sum()) for a in (0,1)],uniquePeerSignatures=len(set(tuple(v) for v in dec[2:5])),oracleThree=ba(np.any(dec[2:5]==z,axis=0)),switches=[int((np.diff(q[te])!=0).sum()) for q in selectors],selector_diff_static=[int((q[te]!=static).sum()) for q in selectors],results=results))
    return dict(fixtures=4,hashes=HASHES,trim=trim,calibration=int(len(cal)),static_selection=int(len(sel)),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
