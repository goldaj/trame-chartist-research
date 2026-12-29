"""Causal selection of donor-asset decoders by observed target performance."""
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
                days.append(t);v.append([Fraction(row['close']),Fraction(row['high']),Fraction(row['low']),Fraction(row['open']),Fraction(row['volume'])])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object),trim


def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])








NAMES=["LAST","COUNT","POOL","BEST90","WORST90","GATE3","GATE2","GATE1","GATE3-LAG30","GATE3-ANTI","GATE3-POOL","GATE3-ORACLE"]
SIZES=[2,18]
def feature(S,g,i):
    a=S[g,i-7:i+1];s=int(a[-1]);return (s,9*s+int(sum(a)),int(sum(a*np.power(2,np.arange(7,-1,-1)))))
def hist(z,k):
    return (np.bincount(z,minlength=k)+4/k)/(len(z)+4)
def fixtures():
    n=0
    for v in product((0,1),repeat=8):
        s=int(v[-1]);c=sum(v);w=sum(x<<(7-i) for i,x in enumerate(v));assert w.bit_count()==c and (w&1)==s;n+=1
    return n

def qualify(total,blocks,n):return total>0 and sum(x>0 for x in blocks)>=n
def gatefixtures():
    n=0
    for ds in product(range(-2,3),repeat=3):
        assert qualify(1,ds,3)==(min(ds)>0)
        assert not qualify(1,ds,3) or qualify(1,ds,2)
        assert not qualify(1,ds,2) or qualify(1,ds,1)
        assert not qualify(0,ds,1)
        n+=1
    return n
def run(roots):
    ts,d,trim=read(roots);stamp=lambda y,m=1:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    S=np.zeros((4,len(ts)),dtype=int);S[:,1:]=(d[:,1:,0]>d[:,:-1,0]).astype(int)
    ix=np.arange(32,len(ts)-1);T=ts[ix+1];tr=T<stamp(2018,7);R=(T>=stamp(2018,7))&(T<stamp(2019))
    K=np.array([[feature(S,g,i) for i in ix] for g in range(4)]);Y=S[:,ix+1];prefix=0
    for g in range(4):
        for i in ix:
            if i%31==0:assert feature(S,g,i)==feature(S[:,:i+1],g,i);prefix+=1
    lookup=[[fit(K[g,tr,j],Y[g,tr],sz) for j,sz in enumerate(SIZES)] for g in range(4)]
    pool=fit(K[:,tr,1].reshape(-1),Y[:,tr].reshape(-1),18)
    out=[]
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        base=(lookup[g][0][K[g,:,0]]>.5).astype(int)
        dp=np.stack([(lookup[p][1][K[g,:,1]]>.5).astype(int) for p in range(4)]+[(pool[K[g,:,1]]>.5).astype(int)])
        def select(a):
            y=Y[g,a-90:a];b=base[a-90:a];v=(dp[:,a-90:a]==y).astype(int)-(b==y).astype(int)
            def vals(v,y):
                return (v[:,y==0].mean(axis=1)+v[:,y==1].mean(axis=1))/2 if len(np.unique(y))==2 else np.zeros(len(v))
            totals=vals(v,y);blocks=np.stack([vals(v[:,i:i+30],y[i:i+30]) for i in (0,30,60)],axis=1)
            order=sorted(range(len(dp)),key=lambda j:(-totals[j],j))
            eligible=[j for j in order if qualify(totals[j],blocks[j],3)]
            gates=[next((j for j in order if qualify(totals[j],blocks[j],n)),-1) for n in (3,2,1)]
            return order[0],order[-1],*gates,eligible
        for k,(lo,hi) in enumerate([(2019,2020),(2020,2022)]):
            te=np.flatnonzero((T>=stamp(lo))&(T<stamp(hi)));y=Y[g,te];n=len(y);alls=[];chosen=[];active=0;oracleEligible=[]
            for a in te:
                assert a>=120 and T[a-120]>=stamp(2018,7) and T[a-1]<T[a]
                best,worst,g3,g2,g1,eligible=select(a);lag=select(a-30)[2]
                active+=g3>=0;assert (g3<0 or g2>=0) and (g2<0 or g1>=0)
                pred=lambda j:base[a] if j<0 else dp[j,a]
                # oracle evaluated only after causal selection of the mask
                z=Y[g,a];oracle=z if any(dp[p,a]==z for p in eligible) else base[a]
                alls.append([base[a],dp[g,a],dp[4,a],pred(best),pred(worst),pred(g3),pred(g2),pred(g1),pred(lag),1-pred(g3) if g3>=0 else base[a],dp[4,a] if g3>=0 else base[a],oracle]);chosen.append([g3,g2,g1,lag])
            a=np.asarray(alls,int);c=np.array(chosen)
            rng=np.random.default_rng(20261229+g*2+k);bi=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            def BA(v):return float((v[y==0].mean()+v[y==1].mean())/2)
            def delta(a,b):
                v=(a==y).astype(int)-(b==y).astype(int);yy=y[bi];vv=v[bi];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);ba=.5*((vv*(yy==0)).sum(axis=1)[ok]/n0[ok]+(vv*(yy==1)).sum(axis=1)[ok]/n1[ok]);return dict(delta=BA(v),lower=float(np.sort(ba)[int(.05*len(ba))]),repairs=int((v==1).sum()),harms=int((v==-1).sum()),flips=int((a!=b).sum()))
            assert (a[:,11]==y).sum()>=(a[:,0]==y).sum()
            out.append(dict(asset=asset,lo=lo,hi=hi,n=n,baseTrain=int(tr.sum()),unused=int(R.sum()),active=[int((c[:,j]>=0).sum()) for j in range(4)],switches=np.count_nonzero(np.diff(c,axis=0),axis=0).tolist(),results=[dict(name=name,ba=BA(a[:,j]==y),vsLAST=delta(a[:,j],a[:,0]),vsCOUNT=delta(a[:,j],a[:,1]),vsPOOL=delta(a[:,j],a[:,2]),vsBEST=delta(a[:,j],a[:,3]),vsLAG=delta(a[:,j],a[:,8]),vsANTI=delta(a[:,j],a[:,9]),vsMASKPOOL=delta(a[:,j],a[:,10])) for j,name in enumerate(NAMES)]))
    return dict(prefix=prefix,synthetic=fixtures(),gatefixtures=gatefixtures(),hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
