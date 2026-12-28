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





def sign(x):return int(x>0)-int(x<0)
def weight(ys,ps):
    n0=sum(y==0 for y in ys);n1=len(ys)-n0
    if n0==0 or n1==0:return 0
    a=sum(y==0 and p==0 for y,p in zip(ys,ps));b=sum(y==1 and p==1 for y,p in zip(ys,ps))
    return a*n1+b*n0-n0*n1
def tokens(own,peers,t,n):
    # At t, pair inputs through t-1 and labels through t are observable.
    w=[weight(own[t-n+1:t+1],p[t-n:t]) for p in peers]
    v=[2*int(p[t])-1 for p in peers]
    z=sign(sum(a*b for a,b in zip(w,v)))
    r=sign(sum(a*b for a,b in zip(w[1:]+w[:1],v)))
    # Selection by absolute signed skill, ties by fixed index; neutral weights give neutral vote.
    k=max(range(3),key=lambda j:(abs(w[j]),-j))
    best=sign(w[k])*v[k]
    return z,r,best
def fixture():
    count=0
    for tup in product(range(2),repeat=8):
        y=tup[:4];p=tup[4:]
        w=weight(y,p);assert w==-weight(y,[1-x for x in p])
        assert w==weight([1-x for x in y],[1-x for x in p])
        count+=2
    for tup in product(range(2),repeat=12):
        own=list(tup[:3]);peers=[list(tup[3+3*j:6+3*j]) for j in range(3)]
        a=tokens(own,peers,2,2)
        assert a==tokens(own+[1], [p+[0] for p in peers],2,2)
        rr=tokens([1-y for y in own],[[1-y for y in p]for p in peers],2,2)
        assert rr==tuple(-x for x in a)
        count+=2
    return count
def run(roots):
    fixtures=fixture();ts,d,trim=read(roots);c=d[:,:,0];l=np.zeros((4,len(ts)),dtype=int);l[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    S=np.zeros((4,len(ts),8),dtype=int)
    for i in range(4):
        own=l[i];peers=[l[j] for j in range(4) if j!=i]
        for t in range(91,len(ts)-1):
            old=tokens(own,peers,t-1,30)
            w=[weight(own[t-30:t],p[t-31:t-1]) for p in peers];v=[2*int(p[t-1])-1 for p in peers]
            sg=[sign(a) for a in w]
            quant=sign(sum(a*b for a,b in zip(sg,v)))
            allneg=sign(-sum(v))
            positive=sign(sum(max(a,0)*b for a,b in zip(w,v)))
            negative=sign(sum(min(a,0)*b for a,b in zip(w,v)))
            rotq=sign(sum(a*b for a,b in zip(sg[1:]+sg[:1],v)))
            S[i,t]=(old[0],quant,allneg,positive,negative,rotq,sum(a>0 for a in w),sum(a==0 for a in w))
    valid=np.array([t for t in range(92,len(ts)-1) if ts[t+1]-ts[t-92]==93*86400]);out=[]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    for lo,hi in [(2019,2020),(2020,2022)]:
        tr=valid[ts[valid+1]<stamp(lo,1)];te=valid[(ts[valid+1]>=stamp(lo,1))&(ts[valid+1]<stamp(hi,1))]
        edges=np.r_[0,np.flatnonzero(np.diff(ts[te+1])!=86400)+1,len(te)];rng=np.random.default_rng(20261228+lo);parts=[]
        for b,q in zip(edges[:-1],edges[1:]):
            n=q-b;a=(rng.integers(0,n,(1000,math.ceil(n/30),1))+np.arange(30)[None,None,:])%n;parts.append(b+a.reshape(1000,-1)[:,:n])
        ix=np.concatenate(parts,axis=1)
        for g,asset in [(0,"BTC")]:
            peers=[i for i in range(4) if i!=g];own=l[g];cnt=4*own+l[peers].sum(axis=0);y=own[te+1];yt=own[tr+1]



            lag,quant,allneg,positive,negative,rotq,npos,nzero=S[g].T
            full=np.array([t for t in range(34,len(ts)-1) if ts[t+1]-ts[t-34]==35*86400 and ts[t+1]<stamp(lo,1)])
            assert np.array_equal(tr,full[full>=92])
            keys=[own,cnt,cnt]+[3*cnt+a+1 for a in (lag,quant,allneg,positive,negative,rotq)]+[4*cnt+npos]
            names=["LAST","COUNT-SHORT","COUNT-FULL","LAG30","SIGN-WEIGHT","ALL-NEG","POSITIVE-ONLY","NEGATIVE-ONLY","ROT-SIGN","N-POS"];sizes=[2,8,8]+[24]*6+[32]
            probs=np.array([fit(x[full],own[full+1],k)[x[te]] if j==2 else fit(x[tr],yt,k)[x[te]] for j,(x,k) in enumerate(zip(keys,sizes))]);dec=probs>.5
            def ba(a):return float((a[y==0].mean()+a[y==1].mean())/2)
            def cmp(a,b):
                diff=(a==y).astype(int)-(b==y).astype(int);yy=y[ix];dd=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((dd*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/nn1[ok])
                return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(y==k)).sum()) for k in (0,1)],harms=[int(((diff==-1)&(y==k)).sum()) for k in (0,1)],flips=int((a!=b).sum()))


            # Keep per-origin vectors internal; compare fixed predictions to same-count/period nulls.
            year=np.array([dt.datetime.fromtimestamp(int(ts[t+1]),tz=dt.timezone.utc).year for t in te])
            month=np.array([dt.datetime.fromtimestamp(int(ts[t+1]),tz=dt.timezone.utc).month for t in te])
            base,lagp=dec[2],dec[3]
            diff=(lagp==y).astype(int)-(base==y).astype(int)
            def metsub(sel):
                z=y[sel];dd=diff[sel]
                return dict(n=int(sel.sum()),flips=int((base[sel]!=lagp[sel]).sum()),repairs=[int(((dd==1)&(z==k)).sum())for k in (0,1)],harms=[int(((dd==-1)&(z==k)).sum())for k in (0,1)],ba_delta=float(.5*(dd[z==0].mean()+dd[z==1].mean())) if len(set(z))==2 else None)
            years=[dict(year=int(j),**metsub(year==j)) for j in np.unique(year)]
            groups=[]
            for gkey in range(8):
                sel=cnt[te]==gkey
                if sel.any():groups.append(dict(state=gkey,**metsub(sel)))
            nulls=[];nrng=np.random.default_rng(20261228+lo+100)
            for block in ("year","month"):
                time=year if block=="year" else 12*year+month
                groups2=[np.flatnonzero((cnt[te]==k)&(time==v)) for k,v in sorted(set(zip(cnt[te],time)))]
                for method in ("shuffle","rotate"):
                    null=[]
                    for _ in range(1000):
                        p=lagp.copy()
                        for group in groups2:
                            p[group]=lagp[nrng.permutation(group)] if method=="shuffle" else np.roll(lagp[group],nrng.integers(len(group)))
                            assert p[group].sum()==lagp[group].sum()
                        assert (p!=base).sum()==(lagp!=base).sum()
                        delta=(p==y).astype(int)-(base==y).astype(int)
                        null.append((ba(delta),int(delta.sum())))
                    ar=np.array(null);nulls.append(dict(block=block,method=method,median=np.median(ar,axis=0).tolist(),q95=np.quantile(ar,.95,axis=0).tolist(),frac_ge_BA=float((ar[:,0]>=ba(diff)-1e-12).mean()),frac_ge_raw=float((ar[:,1]>=diff.sum()).mean()),strata=len(groups2),variable_strata=sum(len(set(lagp[group]))>1 for group in groups2)))
            result=[dict(name=n,ba=ba(dec[j]==y),raw=float((dec[j]==y).mean()),support=int(len(set(keys[j][tr]))),balanced_nll=ba(-np.log(np.where(y,probs[j],1-probs[j]))),vsLAST=cmp(dec[j],dec[0]),vsCOUNT=cmp(dec[j],dec[1]),vsFULL=cmp(dec[j],dec[2]),vsLAG=cmp(dec[j],dec[3]),vsSIGN=cmp(dec[j],dec[4]),vsALLNEG=cmp(dec[j],dec[5])) for j,n in enumerate(names)]
            out.append(dict(asset=asset,lo=lo,hi=hi,train=len(tr),test=len(te),classes=[int((y==a).sum()) for a in (0,1)],train_full=len(full),lag_differences=[int((lag[te]!=a[te]).sum()) for a in (quant,allneg,positive,negative,rotq)],positive_peer_counts=np.bincount(npos[te],minlength=4).tolist(),zero_peer_counts=np.bincount(nzero[te],minlength=4).tolist(),results=result,year_diagnostics=years,state_diagnostics=groups,nulls=nulls))
    return dict(fixtures=fixtures,hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
