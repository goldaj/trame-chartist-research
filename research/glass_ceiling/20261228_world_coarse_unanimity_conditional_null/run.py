"""World D1 robust dominance rank context. Six input directories as in the world-leadership pilot."""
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
def dom(w):
    B=T=0
    for a,qa in w:
        if a>0:
            for b,qb in w:
                if b<0:B+=sign(qa-qb);T+=int(qa==qb)
    return B,T
def robust(w):
    B,T=dom(w)
    return sign(B) if abs(B)>T else 0
def run(roots):
    fixtures=distinct=0
    for w in product(range(-3,4),repeat=5):
        a=[(sign(r),abs(r)) for r in w];B,T=dom(a)
        # strict opposite tie priority, all positive signs before/after negative signs at same rank
        lo=sum(sign(2*qa-(2*qb+1)) for sa,qa in a if sa>0 for sb,qb in a if sb<0)
        hi=sum(sign((2*qa+1)-2*qb) for sa,qa in a if sa>0 for sb,qb in a if sb<0)
        assert lo==B-T and hi==B+T
        assert robust(a)==(sign(lo) if sign(lo)==sign(hi) else 0)
        distinct+=robust(a)!=sign(B);fixtures+=1
    assert distinct>0
    ts,d,trim=read(roots);c=d[:,:,0];S=np.zeros((4,len(ts)),dtype=int);S[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    R=(c[:,1:]-c[:,:-1])/c[:,:-1];A=np.zeros_like(S);C=A.copy();E=A.copy()
    for i in range(4):
        z=[]
        for t in range(16,len(R[i])):
            prev=sorted(abs(x) for x in R[i,t-16:t]);md=(prev[7]+prev[8])/2
            q=min(3,int(abs(R[i,t])/md)) if md>0 else 3
            z.append((sign(R[i,t]),q))
            if len(z)>=6:
                p=z[-6:];A[i,t+1]=robust(p);C[i,t+1]=sign(dom(p)[0]);E[i,t+1]=sign(dom([(sign(x),abs(x)) for x in R[i,t-5:t+1]])[0])
    ix=np.arange(34,len(ts)-1);tt=ts[ix+1];stamp=lambda y:int(dt.datetime(y,1,1,tzinfo=dt.timezone.utc).timestamp())
    out=[];coins=['BTC','ETH','XRP','LTC'];names=['LAST','COUNT','OWN-ROB','OWN-COARSE','OWN-EXACT','PEER-ROB','PEER-COARSE','PEER-EXACT','PEER-LAG','JOINT-ROB','JOINT-COARSE','JOINT-LAG']
    sizes=[2,8,24,24,24,56,56,56,56,168,168,168]
    for g in range(4):
        peers=[i for i in range(4) if i!=g];l=S[g,ix];y=S[g,ix+1];K=4*l+S[peers][:,ix].sum(axis=0)
        p=A[peers][:,ix].sum(axis=0)+3;u=C[peers][:,ix].sum(axis=0)+3;net=E[peers][:,ix].sum(axis=0)+3;lag=A[peers][:,ix-1].sum(axis=0)+3
        a=A[g,ix]+1;b=C[g,ix]+1;z=E[g,ix]+1
        X=[l,K,3*K+a,3*K+b,3*K+z,7*K+p,7*K+u,7*K+net,7*K+lag,21*K+3*p+a,21*K+3*u+b,21*K+3*lag+a]
        assert all(np.max(x)<s and np.min(x)>=0 for x,s in zip(X,sizes))
        for lo,hi in [(2019,2020),(2020,2022)]:
            tr=tt<stamp(lo);te=(tt>=stamp(lo))&(tt<stamp(hi));yte=y[te];n=len(yte)
            prob=[fit(x[tr],y[tr],s)[x[te]] for x,s in zip(X,sizes)];dec=np.array(prob)>.5
            rng=np.random.default_rng(20261228+g*2+lo-2019);ii=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            def ba(v):return float((v[yte==0].mean()+v[yte==1].mean())/2)
            def cmp(a,b):
                diff=(a==yte).astype(int)-(b==yte).astype(int);yy=yte[ii];dd=diff[ii];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);m=.5*((dd*(yy==0)).sum(axis=1)[ok]/n0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/n1[ok])
                return dict(delta=ba(diff),lower=float(np.sort(m)[int(.05*len(m))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((a!=b).sum()))
            base=dec[1]; own=dec[3]!=base; peer=dec[6]!=base; flag=own&peer
            bad=base!=yte; weights=1/(2*np.bincount(yte,minlength=2)[yte]); gain=weights*np.where(bad,1,-1)
            obs=float(gain[flag].sum())
            dates=[dt.datetime.fromtimestamp(int(t),tz=dt.timezone.utc) for t in tt[te]]
            month=np.array([x.year*12+x.month for x in dates])
            def null(strata,seed):
                keys=np.unique(strata,axis=0); groups=[]
                for key in keys:
                    ids=np.flatnonzero(np.all(strata==key,axis=1));k=int(flag[ids].sum())
                    if k:groups.append((ids,k))
                exp=sum(float(gain[ids].mean())*k for ids,k in groups)
                rr=np.random.default_rng(seed);v=[]
                for j in range(2000):
                    v.append(sum(float(gain[rr.choice(ids,k,replace=False)].sum()) for ids,k in groups))
                v=np.array(v)
                return dict(exact_mean=exp,mc_mean=float(v.mean()),q05=float(np.quantile(v,.05)),q95=float(np.quantile(v,.95)),fraction_ge=float((v>=obs-1e-12).mean()),strata_active=len(groups),flips=sum(k for ids,k in groups))
            # Each selected cell fixed count; exact expected value from finite population. Verify fixture by combinations.
            for N in range(1,8):
                fixture=np.arange(N,dtype=float)-1
                for K in range(N+1):
                    values=[sum(fixture[list(combo)]) for combo in combinations(range(N),K)]
                    assert abs(np.mean(values)-fixture.mean()*K)<1e-12
            out.append(dict(asset=coins[g],lo=lo,hi=hi,n=n,base_BA=ba(base==yte),observed_delta=obs,flips=int(flag.sum()),sign_counts=[dict(predicted=i,n=int((base==i).sum()),flips=int(((base==i)&flag).sum()),bad=int(((base==i)&bad).sum()),repairs=int(((base==i)&bad&flag).sum()),harms=int(((base==i)&~bad&flag).sum())) for i in range(2)],sign_null=null(base[:,None].astype(int),20261228+g*20+lo-2019),month_sign_null=null(np.stack((base,month),axis=1),20261229+g*20+lo-2019)))
    return dict(fixtures=fixtures,distinct=distinct,hashes=HASHES,trim=trim,windows=out)
if __name__=='__main__':print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
