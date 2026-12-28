"""World D1 robust dominance rank context. Six input directories as in the world-leadership pilot."""
import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
import datetime as dt, json, calendar, hashlib, sys, math
from pathlib import Path
from fractions import Fraction
import itertools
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






def sign(x):return int(x>0)-int(x<0)
def rank(a):return [sum(y<x for y in a) for x in a]
def area(x,y):return sum(x[i]*y[(i+1)%5]-x[(i+1)%5]*y[i] for i in range(5))
def triangles(x,y):return sum((x[i]-x[0])*(y[i+1]-y[0])-(x[i+1]-x[0])*(y[i]-y[0]) for i in range(1,4))
def assoc(x,y):return sign(sum(sign(x[j]-x[i])*sign(y[j]-y[i]) for i in range(5) for j in range(i+1,5)))
def emit(a,b):
    x=rank(a);y=rank(b);return assoc(x,y)+1,area(x,y)
def vote(z):
    counts=[z.count(i) for i in range(3)]
    return counts.index(max(counts)) if max(counts)>=2 else 3

NAMES=["LAST","COUNT","COUNT-RANK","COUNT-ACTIVITY","COUNT-ASSOC","COUNT-AREA","COUNT-AREA-LAG","COUNT-JOINT"];SIZES=[2,8,32,32,24,24,24,384]
def run(roots):
    fx=nonzero=0;joint=set()
    for q in product(range(3),repeat=10):
        x,y=q[:5],q[5:];s,h=assoc(x,y),area(x,y)
        assert h==triangles(x,y) and h==area(x[1:]+x[:1],y[1:]+y[:1])
        assert assoc(x[::-1],y[::-1])==s and area(x[::-1],y[::-1])==-h and area(y,x)==-h
        joint.add(3*(s+1)+sign(h)+1);nonzero+=h!=0;fx+=1
    assert fx==59049 and joint==set(range(9))
    count=0
    for a in product(range(3),repeat=4):
        r=rank(a)
        for p in itertools.permutations(range(4)):
            assert rank([a[i] for i in p])==[r[i] for i in p];count+=1
    ts,d,trim=read(roots);c=d[:,:,0];vol=d[:,:,4];S=np.zeros((4,len(ts)),dtype=int);S[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    R=np.full((4,len(ts)),-1,dtype=int);V=R.copy();C=R.copy();F=R.copy()
    for t in range(7,len(ts)):
        rr=[c[g,t]/c[g,t-1]-1 for g in range(4)];aa=[sum(vol[g,t]>z for z in vol[g,t-7:t]) for g in range(4)]
        R[:,t]=rank(rr);V[:,t]=rank(aa)
    for t in range(11,len(ts)):
        for g in range(4):
            x=R[g,t-4:t+1].tolist();y=V[g,t-4:t+1].tolist();assert min(x+y)>=0
            C[g,t]=sign(area(x,y))+1;F[g,t]=assoc(x,y)+1
    ix=np.arange(12,len(ts)-1);tt=ts[ix+1];stamp=lambda y:int(dt.datetime(y,1,1,tzinfo=dt.timezone.utc).timestamp())
    coins=['BTC','ETH','XRP','LTC'];out=[]
    for g in range(4):
        peers=[i for i in range(4) if i!=g];l=S[g,ix];y=S[g,ix+1];K=4*l+S[peers][:,ix].sum(axis=0)
        own=C[g,ix];lag=C[g,ix-1];assoc_own=F[g,ix];r=R[g,ix];v=V[g,ix]
        X=np.array([l,K,4*K+r,4*K+v,3*K+assoc_own,3*K+own,3*K+lag,48*K+12*r+3*v+own]);assert all(np.max(x)<s and np.min(x)>=0 for x,s in zip(X,SIZES))
        for lo,hi in [(2019,2020),(2020,2022)]:
            tr=tt<stamp(lo);te=(tt>=stamp(lo))&(tt<stamp(hi));yte=y[te];n=len(yte)
            P=[fit(X[i,tr],y[tr],s)[X[i,te]] for i,s in enumerate(SIZES)];dd=list(np.asarray(P)>.5)
            
            rng=np.random.default_rng(20261228+g*2+lo-2019);ii=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            def ba(v):return float((v[yte==0].mean()+v[yte==1].mean())/2)
            def cmp(a,b):
                diff=(a==yte).astype(int)-(b==yte).astype(int);yy=yte[ii];dv=diff[ii];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);m=.5*((dv*(yy==0)).sum(axis=1)[ok]/n0[ok]+(dv*(yy==1)).sum(axis=1)[ok]/n1[ok])
                return dict(delta=ba(diff),lower=float(np.sort(m)[int(.05*len(m))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((a!=b).sum()))
            results=[dict(name=name,ba=ba(dd[i]==yte),vsLAST=cmp(dd[i],dd[0]),vsCOUNT=cmp(dd[i],dd[1]),vsASSOC=cmp(dd[i],dd[4]),vsLAG=cmp(dd[i],dd[6])) for i,name in enumerate(NAMES)]
            out.append(dict(asset=coins[g],lo=lo,hi=hi,n=n,train=int(tr.sum()),classes=np.bincount(yte,minlength=2).tolist(),results=results))
    return dict(fixtures=fx,joint=sorted(joint),nonzero=nonzero,rank_checks=count,hashes=HASHES,trim=trim,windows=out)
if __name__=='__main__':print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
