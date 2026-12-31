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


def run(roots):
    ts,d,trim=read(roots);stamp=lambda y,m=1:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    signs=(d[:,1:,0]>d[:,:-1,0]).astype(int)
    ix=np.arange(32,len(ts)-1);T=ts[ix+1];tr=T<stamp(2018,7);cal=(T>=stamp(2018,7))&(T<stamp(2019));assert tr.sum()==148 and cal.sum()==184
    # Fit each LAST decoder once, using TRAIN only. No decoder fit on CAL or DEV.
    D=[]
    for g in range(4):
        S=signs[g,ix];l=signs[g,ix-1];cc=np.stack([np.bincount(l[tr&(S==b)],minlength=2) for b in (0,1)])
        D.append(((cc[1]+2)/(cc[1].sum()+4)>(cc[0]+2)/(cc[0].sum()+4)).astype(int))
    D=np.array(D)
    def feature(g,ss,i):
        others=[k for k in range(4) if k!=g]
        l=int(ss[g,i-1]);e=lambda k,j:int(D[k,ss[k,j-2]]!=ss[k,j-1])
        return (l,l*2+e(g,i),l*4+sum(e(k,i) for k in others),l*4+sum(e(k,i-1) for k in others))
    # current known return label i-1, forecast of that return used sign i-2.
    prefix=0;out=[]
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        X=np.array([feature(g,signs,i) for i in ix]);Y=signs[g,ix];last=D[g,signs[g,ix-1]]
        for k,i in enumerate(ix[::31]):assert tuple(X[k*31])==feature(g,signs[:,:i],i);prefix+=1
        hist=np.flatnonzero(cal);sizes=[2,4,8,8]
        def pred(ti,labels,ctx,up):
            cm=np.zeros((2,sizes[ctx]),int)
            for i in hist:cm[labels[i],X[i,ctx]]+=1
            r=[]
            for i in ti:
                z=X[i,ctx];a=(cm[1,z]+2)/(cm[1].sum()+2*sizes[ctx]);b=(cm[0,z]+2)/(cm[0].sum()+2*sizes[ctx]);r.append(a/(a+b))
                if up:cm[labels[i],z]+=1
            return np.array(r)
        for j,(lo,hi) in enumerate([(2019,2020),(2020,2022)]):
            ti=np.flatnonzero((T>=stamp(lo))&(T<stamp(hi)));y=Y[ti];n=len(ti);l=last[ti]
            BA=lambda w:float(.5*(w[y==0].mean()+w[y==1].mean()))
            rng=np.random.default_rng(20261230+g*2+j);bi=((rng.integers(0,n,(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            cw=np.where(y==0,n/(2*(y==0).sum()),n/(2*(y==1).sum()))
            def gain(x,b):
                diff=(x==y).astype(int)-(b==y).astype(int);dd=diff*cw;return dict(gain=float(dd.mean()),lower=float(np.sort(dd[bi].mean(axis=1))[50]),R=int((diff==1).sum()),D=int((diff==-1).sum()))
            results=[];preds={}
            for up in (False,True):
                for ctx,name in enumerate(["CAL-LAST","OWN","PEER","LAG"]):
                    p=pred(ti,Y,ctx,up);assert np.array_equal(p[:25],pred(ti[:25],Y,ctx,up));m=Y.copy();m[ti[0]]=1-m[ti[0]];assert p[0]==pred(ti[:1],m,ctx,up)[0]
                    dec=(p>.5+1e-12).astype(int);r=dict(name=name,online=up,BA=BA(dec==y),fixedLAST=BA(l==y),vsLAST=gain(dec,l))
                    if ctx:r["vsCAL"]=gain(dec,preds[0])
                    if ctx==3:r["vsPEER"]=gain(dec,preds[2])
                    if ctx==2:r["oracleVsLAST"]=BA((dec==y)|(l==y))
                    preds[ctx]=dec;results.append(r)
            out.append(dict(asset=asset,lo=lo,hi=hi,n=n,results=results))
    return dict(train=int(tr.sum()),cal=int(cal.sum()),prefix=prefix,hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
