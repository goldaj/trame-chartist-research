"""Relative midpoint level contacts across four assets, matched previous closes."""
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


NAMES=[f"{ctx}-DECAY{N}" for N in (30,90) for ctx in ("FREQ","LOCAL","PEER","LAG")]
def run(roots):
    ts,d,trim=read(roots);stamp=lambda y,m=1:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    re=np.zeros(d.shape[:2],dtype=int)
    for g in range(4):
        for i in range(1,len(ts)):
            q=(d[g,i,0]-d[g,i-1,0])/d[g,i-1,0]
            re[g,i]=round(q*1000000)
    ix=np.arange(32,len(ts)-1);T=ts[ix+1];tr=T<stamp(2018,7);cal=(T>=stamp(2018,7))&(T<stamp(2019))
    assert tr.sum()==148 and cal.sum()==184
    # Label thresholds fitted on TRAIN target only; peers use own threshold from TRAIN.
    a=abs(re);cuts=np.quantile(a[:,ix[tr]+1],[.2,.4,.6,.8],axis=1).T
    med=np.median(a[:,ix[tr]+1],axis=1)
    output=[];prefix=0
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        others=[k for k in range(4) if k!=g]
        def feat(z,i):
            s=int(re[g,i]>0)
            return [0,sum(z[g,i-j]>med[g] for j in range(3)),sum(z[k,i]>med[k] for k in others),sum(z[k,i-1]>med[k] for k in others)]
        X=np.array([feat(a,i) for i in ix]);Y=np.searchsorted(cuts[g],a[g,ix+1],side="right");S=(d[g,ix+1,0]>d[g,ix,0]).astype(int)
        # actual close direction (not rounded)
        l=(d[g,ix,0]>d[g,ix-1,0]).astype(int)
        cc=np.stack([np.bincount(l[tr&(S==b)],minlength=2) for b in (0,1)])
        direction=(cc[1]+2)/(cc[1].sum()+4)>(cc[0]+2)/(cc[0].sum()+4)
        for k,i in enumerate(ix[::31]):
            assert list(X[k*31])==feat(a[:,:i+1],i);prefix+=1
        hist=np.flatnonzero(tr|cal)
        def pred(j,ti,y):
            from collections import deque
            name=NAMES[j];context=("FREQ","LOCAL","PEER","LAG").index(name.split("-")[0]);roll="ROLL" in name;N=int(name.split("-")[1].replace("ROLL","").replace("DECAY",""));alpha=2/(N+1)
            cm=np.zeros((1 if context==0 else 4,5),float);hh=deque(hist[-N:] if roll else hist)
            for i in hh:
                if not roll:cm*=1-alpha
                cm[X[i,context],y[i]]+=1 if roll else alpha*N
            if not roll:cm*=N/cm.sum()
            out=[]
            for i in ti:
                z=X[i,context];p=(cm[z]+.5)/(cm[z].sum()+2.5);out.append(p)
                if roll:
                    cm[z,y[i]]+=1;hh.append(i)
                    if len(hh)>N:
                        old=hh.popleft();cm[X[old,context],y[old]]-=1
                else:
                    cm*=1-alpha;cm[z,y[i]]+=alpha*N
                assert abs(cm.sum()-N)<1e-8 and np.all(cm>=-1e-12)
            return np.array(out)
        for j,(lo,hi) in enumerate([(2019,2020),(2020,2022)]):
            ti=np.flatnonzero((T>=stamp(lo))&(T<stamp(hi)));y=Y[ti];n=len(ti);sy=S[ti];pr=direction[l[ti]]
            BA=lambda w:float(.5*(w[sy==0].mean()+w[sy==1].mean()))
            rng=np.random.default_rng(20261230+g*2+j);bi=((rng.integers(0,n,(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            def gain(x,y):
                dd=x-y;return dict(gain=float(dd.mean()),lower=float(np.sort(dd[bi].mean(axis=1))[50]))
            scores=[];loss=[];prob=[]
            for k,name in enumerate(NAMES):
                p=pred(k,ti,Y);assert np.allclose(p.sum(axis=1),1) and np.all(p>0)
                assert np.array_equal(p[:25],pred(k,ti[:25],Y))
                m=Y.copy();m[ti[0]]=(m[ti[0]]+1)%5;assert np.array_equal(p[0],pred(k,ti[:1],m)[0])
                z=((p.cumsum(axis=1)[:,:4]-(y[:,None]<=np.arange(4)))**2).mean(axis=1);tok=(p>=p.max(axis=1,keepdims=True)-1e-12).argmax(axis=1)==y
                r=dict(name=name,brier=float(z.mean()),logloss=float(-np.log(p[np.arange(n),y]).mean()),amplitudeExact=float(tok.mean()),jointExact=float((tok&(pr==sy)).mean()),directionBA=BA(pr==sy))
                if k%4:r["vsFreq"]=gain(loss[k-k%4],z)
                if k%4>=2:r["vsLocal"]=gain(loss[k-k%4+1],z)
                if k%4==3:r["vsPeer"]=gain(loss[k-1],z)
                prob.append(p);loss.append(z);scores.append(r)
            output.append(dict(asset=asset,lo=lo,hi=hi,n=n,results=scores))
    return dict(train=int(tr.sum()),cal=int(cal.sum()),prefix=prefix,hashes=HASHES,trim=trim,windows=output)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
