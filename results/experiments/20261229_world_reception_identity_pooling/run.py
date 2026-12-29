"""Multi-asset reception identities: compare count versus peer identities and staleness."""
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







NAMES=["LAST","COUNT8","FULL","ZERO","CARRY","UNKNOWN","AGE","FULL-ID","CARRY-ID","FRESH-ID","STALE-ID","MASK-ID"]
SIZES=[2,18,8,8,8,20,40,16,16,54,128,64]
PAIRS=[(7,2),(8,4),(9,5),(10,6)]
POOLS=[(j,k,l) for j,k in PAIRS for l in (4,16)]
OUTNAMES=NAMES+[NAMES[j]+"-POOL"+str(l) for j,k,l in POOLS]
MODES=["rotated-fixed","weekly-outage","staggered-delay"]
def schedule(p,j,mode):
    if mode==0:return j+(p%2)
    if mode==1:return j+3 if (j+p)%7 in (0,1) else j
    return j+(j+2*p)%3
def observed(S,mode):
    q=np.zeros_like(S)-1
    for p in range(len(S)):
        pending={};latest=-1
        for t in range(1,S.shape[1]):
            r=schedule(p,t,mode);assert r>=t
            pending[r]=max(t,pending.get(r,-1))
            latest=max(latest,pending.pop(t,-1))
            q[p,t]=latest
    return q
def features(S,g,ix,Q):
    peers=[p for p in range(4) if p!=g];own=S[g,ix];cnt=np.array([S[g,i-7:i+1].sum() for i in ix]);ks=[];mask=[]
    for i,s,k in zip(ix,own,cnt):
        latest=Q[peers,i];assert np.all(latest<=i)
        fresh=latest==i;known=latest>=1
        vals=np.array([S[p,l] if l>=1 else 0 for p,l in zip(peers,latest)])
        f=int((fresh*vals).sum());carry=int(vals.sum());m=int((~fresh).sum())
        # Pair (missing count, fresh positive count), ten feasible values.
        unknown=m*(9-m)//2+f
        # AGE adds an explicit at-least-two-days flag, no future event.
        age=int(np.any(i-latest>=2))
        # IDs: peer order fixed by asset identity. Missing is not negative.
        def pack(v,b):return sum(int(q)*b**j for j,q in enumerate(v))
        full_id=pack(S[peers,i],2);carry_id=pack(vals,2)
        fresh_id=pack(np.where(fresh,vals+1,0),3)
        stale_id=pack(np.where(fresh,vals+2,vals),4)
        mask_id=pack(~fresh,2)
        ks.append([s,9*s+k,4*s+S[peers,i].sum(),4*s+f,4*s+carry,10*s+unknown,20*s+2*unknown+age,8*s+full_id,8*s+carry_id,27*s+fresh_id,64*s+stale_id,32*s+4*mask_id+carry])
        mask.append([m,int((i-latest).max()),int((~known).sum())])
    A=np.array(ks,dtype=int);assert all((A[:,j]<sz).all() and (A[:,j]>=0).all() for j,sz in enumerate(SIZES))
    return A,np.array(mask)
def run(roots):
    ts,d,trim=read(roots);stamp=lambda y,m=1:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    S=np.zeros((4,len(ts)),dtype=int);S[:,1:]=(d[:,1:,0]>d[:,:-1,0]).astype(int)
    ix=np.arange(20,len(ts)-1);T=ts[ix+1];tr=T<stamp(2018,7)
    out=[];fixtures=0
    for mode in range(3):
        Q=observed(S,mode)
        for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
            Y=S[g,ix+1];K,mask=features(S,g,ix,Q)
            for i in ix[::31]:
                P=observed(S[:,:i+1],mode);z,_=features(S[:,:i+1],g,np.array([i]),P)
                assert np.array_equal(z[0],K[i-ix[0]]);fixtures+=1
            probs=np.column_stack([fit(K[tr,j],Y[tr],sz)[K[:,j]] for j,sz in enumerate(SIZES)])
            ext=[];supports=[]
            for j,k,l in POOLS:
                n=np.bincount(K[tr,j],minlength=SIZES[j])[K[:,j]]
                w=n/(n+l);assert np.all((w>=0)&(w<=1))
                p=w*probs[:,j]+(1-w)*probs[:,k];assert np.array_equal(p[n==0],probs[n==0,k])
                ext.append(p);supports.append(n)
            dd=(np.column_stack([probs]+ext)>.5).astype(int)
            for k,(lo,hi) in enumerate([(2019,2020),(2020,2022)]):
                te=(T>=stamp(lo))&(T<stamp(hi));y=Y[te];a=dd[te];n=len(y)
                rng=np.random.default_rng(20261229+g*2+k);bi=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
                def BA(v):return float((v[y==0].mean()+v[y==1].mean())/2)
                def delta(a,b):
                    v=(a==y).astype(int)-(b==y).astype(int);yy=y[bi];vv=v[bi];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);ba=.5*((vv*(yy==0)).sum(axis=1)[ok]/n0[ok]+(vv*(yy==1)).sum(axis=1)[ok]/n1[ok]);return dict(delta=BA(v),lower=float(np.sort(ba)[int(.05*len(ba))]),repairs=int((v==1).sum()),harms=int((v==-1).sum()),flips=int((a!=b).sum()))
                out.append(dict(mode=MODES[mode],asset=asset,lo=lo,hi=hi,n=n,baseTrain=int(tr.sum()),missingOrigins=int((mask[te,0]>0).sum()),stale2Origins=int((mask[te,1]>=2).sum()),results=[dict(name=name,ba=BA(a[:,j]==y),vsLAST=delta(a[:,j],a[:,0]),vsCOUNT=delta(a[:,j],a[:,1]),vsFULL=delta(a[:,j],a[:,2]),vsZERO=delta(a[:,j],a[:,3]),vsCARRY=delta(a[:,j],a[:,4]),vsUNKNOWN=delta(a[:,j],a[:,5]),vsFULLID=delta(a[:,j],a[:,7]),vsPARENT=delta(a[:,j],a[:,POOLS[j-len(NAMES)][1]]) if j>=len(NAMES) else None,vsCHILD=delta(a[:,j],a[:,POOLS[j-len(NAMES)][0]]) if j>=len(NAMES) else None,support=dict(zero=int((supports[j-len(NAMES)][te]==0).sum()),median=float(np.median(supports[j-len(NAMES)][te]))) if j>=len(NAMES) else None) for j,name in enumerate(OUTNAMES)]))
    return dict(fixtures=fixtures,hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
