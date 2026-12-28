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

def corr(a,b):
    n=len(a);x=n*np.dot(a,a)-a.sum()**2;y=n*np.dot(b,b)-b.sum()**2
    if x<=0 or y<=0:return 0.
    return float((n*np.dot(a,b)-a.sum()*b.sum())/math.sqrt(x*y))
def pair(a,b):
    return corr(b[:-1],a[1:]),corr(a[:-1],b[1:])
def votes(a,b,s):
    L,R=pair(a,b);A=int(abs(L)>abs(R)+1e-12);B=int(abs(R)>abs(L)+1e-12)
    return int(np.sign(L))*s,A*int(np.sign(L))*s,B*int(np.sign(R))*s,A,A*int(np.sign(R))*s,A*s
def run(roots):
    fixtures=0
    words=[np.array(t) for t in product((-1,0,1),repeat=4)]
    for a in words:
        for b in words:
            x=np.array(pair(a,b));assert np.allclose(x,np.array(pair(a[::-1],b[::-1]))[::-1],atol=1e-12)
            assert np.allclose(x,np.array(pair(b,a))[::-1],atol=1e-12)
            assert np.allclose(x,-np.array(pair(-a,b)),atol=1e-12)
            assert np.allclose(x,np.array(pair(2*a+3,3*b+5)),atol=1e-12)
            w=votes(a,b,1)
            if abs(abs(x[0])-abs(x[1]))<=1e-12:assert w[1:]==(0,0,0,0,0)
            assert abs(w[4])<=w[3] and abs(w[5])==w[3]
            if abs(x[0])>1e-12 and abs(x[1])>1e-12 and abs(abs(x[0])-abs(x[1]))>1e-12:assert abs(w[1])+abs(w[2])==1
            if w[3]==0:assert w[1]==w[4]==w[5]==0
            fixtures+=1
    assert pair(np.ones(4),np.ones(4))==(0.,0.)
    ts,d,trim=read(roots);c=d[:,:,0];l=np.zeros((4,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    z=c.astype(float);r=np.zeros(z.shape);r[:,1:]=np.log(z[:,1:]/z[:,:-1]);sg=2*l-1
    F=np.zeros((4,4,len(ts),6),dtype=int);S=np.zeros((4,4,len(ts)),dtype=int)
    for t in range(32,len(ts)):
        for i,j in product(range(4),repeat=2):
            if i==j:continue
            F[i,j,t]=votes(r[i,t-31:t+1],r[j,t-31:t+1],int(np.sign(r[j,t])))
            S[i,j,t]=votes(sg[i,t-31:t+1],sg[j,t-31:t+1],int(sg[j,t]))[1]
    valid=np.array([t for t in range(33,len(ts)-1) if ts[t+1]-ts[t-33]==34*86400]);out=[]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    for lo,hi in [(2019,2020),(2020,2022)]:
        tr=valid[ts[valid+1]<stamp(lo,1)];te=valid[(ts[valid+1]>=stamp(lo,1))&(ts[valid+1]<stamp(hi,1))]
        edges=np.r_[0,np.flatnonzero(np.diff(ts[te+1])!=86400)+1,len(te)];rng=np.random.default_rng(20261228+lo);parts=[]
        for b,q in zip(edges[:-1],edges[1:]):
            n=q-b;a=(rng.integers(0,n,(1000,math.ceil(n/30),1))+np.arange(30)[None,None,:])%n;parts.append(b+a.reshape(1000,-1)[:,:n])
        ix=np.concatenate(parts,axis=1)
        for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
            peers=[i for i in range(4) if i!=g];own=l[g];cnt=4*own+l[peers].sum(axis=0);y=own[te+1];yt=own[tr+1]

            allv,lead,reverse,active,match,mask=F[g,peers].sum(axis=0).T
            signvote=S[g,peers].sum(axis=0)
            keys=[own,cnt,7*cnt+allv+3,7*cnt+lead+3,7*cnt+reverse+3,7*cnt+match+3,7*cnt+mask+3,7*cnt+np.roll(match,1)+3]
            names=["LAST","COUNT","ALL","LEAD","REVERSE","MATCH-R","MASK","LAG-MATCH"];sizes=[2,8,56,56,56,56,56,56]
            probs=np.array([fit(x[tr],yt,s)[x[te]] for x,s in zip(keys,sizes)]);dec=probs>.5
            def ba(a):return float((a[y==0].mean()+a[y==1].mean())/2)
            def cmp(a,b):
                diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
                return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(y==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(y==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))
            result=[dict(name=n,ba=ba(dec[j]==y),raw=float((dec[j]==y).mean()),support=int(len(set(keys[j][tr]))),balanced_nll=ba(-np.log(np.where(y,probs[j],1-probs[j]))),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1]),vsLEAD=cmp(dec[j],dec[3]),vsLAG=cmp(dec[j],dec[7]),vsMATCH=cmp(dec[j],dec[5])) for j,n in enumerate(names)]
            out.append(dict(asset=asset,lo=lo,hi=hi,train=len(tr),test=len(te),classes=[int((y==a).sum()) for a in (0,1)],lead_active_total=int(active[te].sum()),lead_active_days=int((active[te]>0).sum()),lead_vs_reverse=int((lead[te]!=reverse[te]).sum()),lead_vs_match=int((lead[te]!=match[te]).sum()),lead_vs_mask=int((lead[te]!=mask[te]).sum()),lead_vs_lag=int((match[te]!=np.roll(match,1)[te]).sum()),zero_activation_days=int((active[te]==0).sum()),zero_lead_votes=int((lead[te]==0).sum()),zero_matched_votes=int((match[te]==0).sum()),same_mask_nonzero_pair_votes=int((np.abs(F[g,peers][:,te,1])==np.abs(F[g,peers][:,te,4])).sum()),results=result))
    return dict(fixtures=fixtures,hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
