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
                days.append(t);v.append([Fraction(row['close']),Fraction(row['high']),Fraction(row['low']),Fraction(row['open'])])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object),trim


def fit(x,y,k):
    f=np.stack([np.bincount(x[y==a],minlength=k)+4/k for a in range(2)]);f/=f.sum(axis=1,keepdims=True)
    return f[1]/(f[0]+f[1])





def ordkey(a):return sum(sum(y<x for y in a)*4**(3-i) for i,x in enumerate(a))
ORDERS=sorted(set(ordkey(a) for a in itertools.product(range(4),repeat=4)));assert len(ORDERS)==75
OMAP={v:i for i,v in enumerate(ORDERS)}
def emit(a):
    w,x,y,z=a;n=(w-y)*(x-z);d=(w-z)*(x-y)
    if d<0:n=-n;d=-d
    if d==0:return 5,11
    if n<0:return 0,0 if n< -d else 1 if n== -d else 2
    if n==0:return 1,3
    if n<d:return 2,4 if 2*n<d else 5 if 2*n==d else 6
    if n==d:return 3,7
    return 4,8 if n<2*d else 9 if n==2*d else 10
def keys(a,b,l):
    c,f=emit(a);g=emit(b)[1];o=OMAP[ordkey(a)]
    return (l,75*l+o,6*l+c,12*l+f,12*l+g,900*l+12*o+f)

def vote(z):
    counts=[z.count(i) for i in range(6)]
    return counts.index(max(counts)) if max(counts)>=2 else 6
NAMES=['LAST','COUNT','COARSE','FINE','COUNT-OWN','COUNT-PEER','COUNT-PEER-LAG','UNANIMITY'];SIZES=[2,8,12,24,48,56,56]
def run(roots):
    from itertools import product,permutations
    fx=n=0;aliases={};codes=set()
    for a in product(range(1,6),repeat=4):
        e=emit(a);assert e==emit(tuple(3*x+17 for x in a))
        assert e==emit(tuple(Fraction(x,1+x) for x in a));assert e==emit(a[::-1]);assert aliases.setdefault(ordkey(a),e[0])==e[0];codes.add(e[1]);fx+=1
    assert len(aliases)==75 and len(codes)==9
    for a in permutations((1,3,4,7)):codes.add(emit(a)[1]);n+=1
    assert codes==set(range(12))
    count=0
    for z in product(range(6),repeat=3):
        v=vote(list(z));assert v==vote(list(z)[::-1]);assert (v!=6)==(len(set(z))<3);count+=1
    ts,d,trim=read(roots);c=d[:,:,0];S=np.zeros((4,len(ts)),dtype=int);S[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    C=np.full((4,len(ts)), -1,dtype=int);F=C.copy()
    for i in range(4):
        for t in range(3,len(ts)):
            C[i,t],F[i,t]=emit(c[i,t-3:t+1])
    ix=np.arange(4,len(ts)-1);tt=ts[ix+1];stamp=lambda y:int(dt.datetime(y,1,1,tzinfo=dt.timezone.utc).timestamp())
    coins=['BTC','ETH','XRP','LTC'];out=[]
    for g in range(4):
        peers=[i for i in range(4) if i!=g];l=S[g,ix];y=S[g,ix+1];K=4*l+S[peers][:,ix].sum(axis=0)
        own=C[g,ix];peer=np.array([vote(C[peers,t].tolist()) for t in ix]);lag=np.array([vote(C[peers,t-1].tolist()) for t in ix])
        X=np.array([l,K,6*l+own,12*l+F[g,ix],6*K+own,7*K+peer,7*K+lag]);assert all(np.max(x)<s and np.min(x)>=0 for x,s in zip(X,SIZES))
        for lo,hi in [(2019,2020),(2020,2022)]:
            tr=tt<stamp(lo);te=(tt>=stamp(lo))&(tt<stamp(hi));yte=y[te];n=len(yte)
            P=[fit(X[i,tr],y[tr],s)[X[i,te]] for i,s in enumerate(SIZES)];dd=list(np.asarray(P)>.5)
            dd.append(dd[1]^((dd[4]!=dd[1])&(dd[5]!=dd[1])))
            rng=np.random.default_rng(20261228+g*2+lo-2019);ii=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            def ba(v):return float((v[yte==0].mean()+v[yte==1].mean())/2)
            def cmp(a,b):
                diff=(a==yte).astype(int)-(b==yte).astype(int);yy=yte[ii];dv=diff[ii];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);m=.5*((dv*(yy==0)).sum(axis=1)[ok]/n0[ok]+(dv*(yy==1)).sum(axis=1)[ok]/n1[ok])
                return dict(delta=ba(diff),lower=float(np.sort(m)[int(.05*len(m))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((a!=b).sum()))
            results=[dict(name=name,ba=ba(dd[i]==yte),vsLAST=cmp(dd[i],dd[0]),vsCOUNT=cmp(dd[i],dd[1]),vsCOARSE=cmp(dd[i],dd[2]),vsPEERLAG=cmp(dd[i],dd[6])) for i,name in enumerate(NAMES)]
            out.append(dict(asset=coins[g],lo=lo,hi=hi,n=n,train=int(tr.sum()),classes=np.bincount(yte,minlength=2).tolist(),results=results))
    return dict(fixtures=fx,extra=24,weak_orders=len(aliases),vote_fixtures=count,hashes=HASHES,trim=trim,windows=out)
if __name__=='__main__':print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
