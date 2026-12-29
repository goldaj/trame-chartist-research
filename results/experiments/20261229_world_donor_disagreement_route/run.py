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









SIZES=[2,18,3,3,3,9,9]
NAMES=["LAST","COUNT","OWN","PEERS","FIXED","CONTEXT","CONTEXT-LAG","CONTEXT-REVERSE"]
def band(p):return min(2,math.floor(3*p))
def rank(v,a):return (sum(x<v for x in a)+.5*sum(x==v for x in a))/len(a)
def feature(z,i):
    a=[int(z[k][0]>z[k-1][0]) for k in range(i-7,i+1)]
    c,h,l,o,v=z[i];hist=z[i-16:i];x=band(rank((h-l)/c,[(r[1]-r[2])/r[0] for r in hist]));w=band(rank(v,[r[4] for r in hist]));s=band(.5 if h==l else (c-l)/(h-l))
    return (a[-1],9*a[-1]+sum(a),x,w,s,x*3+w,x*3+s)
def BA(v,y):return .5*(v[...,y==0].mean(axis=-1)+v[...,y==1].mean(axis=-1))
def run(roots):
    ts,d,trim=read(roots);stamp=lambda y,m=1:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    S=np.zeros((4,len(ts)),dtype=int);S[:,1:]=(d[:,1:,0]>d[:,:-1,0]).astype(int)
    ix=np.arange(32,len(ts)-1);T=ts[ix+1];tr=T<stamp(2018,7);unused=(T>=stamp(2018,7))&(T<stamp(2019))
    K=np.array([[feature(d[g],i) for i in ix] for g in range(4)])
    L=np.array([[feature(d[g],i-7) for i in ix] for g in range(4)])
    Y=S[:,ix+1];prefix=0
    for g in range(4):
        for i in ix:
            if i%31==0:assert feature(d[g],i)==feature(d[g,:i+1],i) and feature(d[g],i-7)==feature(d[g,:i-6],i-7);prefix+=1
    assert feature([(100,100,100,100,1)]*33,32)==(0,0,1,1,1,4,4)
    fixtures=1
    for v in [0,.3333333333333333,.5,.6666666666666666,1]:assert 0<=band(v)<=2;fixtures+=1
    assert rank(0,[1,1])==0 and rank(1,[1,1])==.5 and rank(2,[1,1])==1;fixtures+=3
    out=[]
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        own=np.stack([fit(K[g,tr,j],Y[g,tr],sz)[K[g,:,j]] for j,sz in enumerate(SIZES)])
        others=[p for p in range(4) if p!=g]
        pp=np.stack([fit(K[p,tr,j],Y[g,tr],SIZES[j])[K[p,:,j]] for p in others for j in range(2,7)])
        lp=np.stack([fit(L[p,tr,j],Y[g,tr],SIZES[j])[L[p,:,j]] for p in others for j in range(2,7)])
        a=own[2:].mean(axis=0);b=pp.mean(axis=0)
        base=own[0]>.5
        donors=(pp.reshape(3,5,-1).mean(axis=1)>.5)
        lagdonors=(lp.reshape(3,5,-1).mean(axis=1)>.5)
        # CAL only. Three donors; one context per LAST direction and disagreement count.
        cal=np.flatnonzero(unused);blocks=np.array_split(cal,3)
        context=4*base.astype(int)+(donors!=base).sum(axis=0)
        lagcontext=4*base.astype(int)+(lagdonors!=base).sum(axis=0)
        def select(mask):
            best=-1;score=0
            for j in range(3):
                n=0;gs=[]
                for idx in blocks:
                    ys=Y[g,idx];q=idx[mask[idx]&(donors[j,idx]!=base[idx])]
                    n+=len(q)
                    if len(q)==0:gs.append(0);continue
                    delta=(donors[j,q]==Y[g,q]).astype(int)-(base[q]==Y[g,q]).astype(int)
                    gs.append(float(np.sum(delta/np.where(Y[g,q]==1,(ys==1).sum(),(ys==0).sum()))/2))
                gain=sum(gs)
                if n>=12 and sum(x>0 for x in gs)>=2 and gain>score:
                    best=j;score=gain
            return best
        fixedid=select(np.ones(len(T),bool));route=[select(context==cl) for cl in range(8)]
        def routed(states,pool):
            p=base.copy();ids=np.full(len(T),-1)
            for cl in range(8):
                j=route[cl]
                if j>=0:
                    m=states==cl;p[m]=pool[j,m];ids[m]=j
            return p,ids
        main,rids=routed(context,donors);lag,lids=routed(lagcontext,lagdonors);reverse,_=routed(4*base.astype(int)+3-(donors!=base).sum(axis=0),donors)
        fixed=base if fixedid<0 else donors[fixedid]
        pred=np.stack([base,own[1]>.5,a>.5,b>.5,fixed,main,lag,reverse])
        for k,(lo,hi) in enumerate([(2019,2020),(2020,2022)]):
            te=(T>=stamp(lo))&(T<stamp(hi));y=Y[g,te];n=len(y);p=pred[:,te];ok=(p==y).astype(int)
            rng=np.random.default_rng(20261229+g*2+k);bi=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            def cmp(j,b):
                diff=ok[j]-ok[b];yy=y[bi];vv=diff[bi];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);good=(n0>0)&(n1>0);ba=.5*((vv*(yy==0)).sum(axis=1)[good]/n0[good]+(vv*(yy==1)).sum(axis=1)[good]/n1[good]);return dict(delta=float(BA(diff,y)),lower=float(np.sort(ba)[int(.05*len(ba))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()))
            baseok=ok[0].astype(bool);oracle=baseok|((donors[:,te]==y).any(axis=0))
            out.append(dict(asset=asset,lo=lo,hi=hi,n=n,baseTrain=int(tr.sum()),cal=int(unused.sum()),route=route,fixedid=fixedid,routeCounts=[int((rids[te]==v).sum()) for v in [-1,0,1,2]],lagCounts=[int((lids[te]==v).sum()) for v in [-1,0,1,2]],results=[dict(name=name,ba=float(BA(ok[j],y)),vsLAST=cmp(j,0),vsCOUNT=cmp(j,1),vsFIXED=cmp(j,4),vsLAG=cmp(j,6)) for j,name in enumerate(NAMES)],oracle=float(BA(oracle,y))))
    return dict(prefix=prefix,fixtures=fixtures,hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
