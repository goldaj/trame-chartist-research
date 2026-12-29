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









def BA(v,y):return .5*(v[...,y==0].mean(axis=-1)+v[...,y==1].mean(axis=-1))
NAMES=["LAST","COUNT","LOCAL-CENTERS","JOINT-CENTERS","PAIR-CENTERS","LAST-LOCAL-CENTERS","LAST-JOINT-CENTERS","LAST-PAIR-CENTERS","LAST-LOCAL-AGE","LAST-JOINT-AGE","LAST-ROT","LAST-LAG"]
SIZES=[2,18,65,65,65,130,130,130,10,10,130,130]
def band(x,ref):
    return min(2,math.floor(3*(sum(z<x for z in ref)+.5*sum(z==x for z in ref))/len(ref)))
def worldword(d,i):
    a=[]
    for z in d:
        v=[band((z[k,1]-z[k,2])/z[k,0],[(r[1]-r[2])/r[0] for r in z[k-16:k]]) for k in range(i-8,i+1)]
        a.append(tuple((min(x,y),max(x,y)) for x,y in zip(v[:-1],v[1:])))
    return tuple(zip(*a))
def mem(w,joint):
    s=list(w[0]);ages=[1]*4;resets=[0]*4
    for v in w[1:]:
        q=[(max(x[0],y[0]),min(x[1],y[1])) for x,y in zip(s,v)]
        fail=[x>y for x,y in q]
        for j in range(4):
            if fail[j] or (joint and any(fail)):
                s[j]=v[j];ages[j]=1;resets[j]+=1
            else:s[j]=q[j];ages[j]+=1
    assert all(x<=y for x,y in s)
    return tuple(sum(z) for z in s),tuple(ages),tuple(resets)
def centers(s,g):return 13*s[g]+sum(s[j] for j in range(4) if j!=g)
def features(d,i,g):
    w=worldword(d,i);l,la,lr=mem(w,False);j,ja,jr=mem(w,True)
    p=tuple(sum(z) for z in w[-1]);shift={g:0, (g+1)%4:1,(g+2)%4:2,(g+3)%4:3}
    rot=tuple(tuple(w[(k+shift[h])%8][h] for h in range(4)) for k in range(8))
    rr=mem(rot,False)[0];lag=mem(worldword(d,i-7),False)[0]
    a=[int(d[g,k,0]>d[g,k-1,0]) for k in range(i-7,i+1)];last=a[-1]
    cl,cj,cp,cr,ct=[centers(z,g) for z in (l,j,p,rr,lag)]
    younger=sum(x<y for x,y in zip(la,ja))
    return (last,9*last+sum(a),cl,cj,cp,65*last+cl,65*last+cj,65*last+cp,5*last+sum(x>=4 for x in la),5*last+sum(x>=4 for x in ja),65*last+cr,65*last+ct),(cl!=cj,la!=ja,sum(lr),sum(jr),cl!=cr,sum(x>=4 for x in la),sum(x>=4 for x in ja),younger)
def check():
    ints=[(a,b) for a in range(3) for b in range(a,3)];n=0
    # Isolated rupture can reset all axes but does not erase their local memory.
    for a,b,c,d in product(ints,repeat=4):
        w=((a,b,c,d),((2,2),b,c,d))
        l,la,lr=mem(w,False);j,ja,jr=mem(w,True);assert all(x>=y for x,y in zip(la,ja))
        for mode in (False,True):
            q=mem(w,mode);r=mem(tuple(x[::-1] for x in w),mode);assert all(a==b[::-1] for a,b in zip(q,r))
        n+=1
    assert mem((((0,0),)*4,((2,2),(0,0),(0,0),(0,0))),False)[1]==(1,2,2,2)
    assert mem((((0,0),)*4,((2,2),(0,0),(0,0),(0,0))),True)[1]==(1,1,1,1)
    w=(((0,0),)*4,((2,2),(0,1),(0,0),(0,0)),((2,2),(1,1),(0,0),(0,0)))
    assert mem(w,False)[1][1]==1 and mem(w,True)[1][1]==2
    return n+3
def run(roots):
    ts,d,trim=read(roots);stamp=lambda y,m=1:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    ix=np.arange(32,len(ts)-1);T=ts[ix+1];tr=T<stamp(2018,7);unused=(T>=stamp(2018,7))&(T<stamp(2019))
    Y=(d[:,ix+1,0]>d[:,ix,0]).astype(int);prefix=0
    K=[];G=[]
    for g in range(4):
        pairs=[features(d,i,g) for i in ix];K.append([p[0] for p in pairs]);G.append([p[1] for p in pairs])
        for i in ix:
            if i%31==0:assert features(d,i,g)==features(d[:,:i+1],i,g);prefix+=1
    K=np.array(K);G=np.array(G);assert all((K[:,:,j]>=0).all() and (K[:,:,j]<sz).all() for j,sz in enumerate(SIZES))
    fixtures=check();out=[]
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        p=np.stack([fit(K[g,tr,j],Y[g,tr],sz)[K[g,:,j]] for j,sz in enumerate(SIZES)])>.5
        for k,(lo,hi) in enumerate([(2019,2020),(2020,2022)]):
            te=(T>=stamp(lo))&(T<stamp(hi));y=Y[g,te];n=len(y);ok=(p[:,te]==y).astype(int);rng=np.random.default_rng(20261229+g*2+k)
            bi=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            def cmp(j,b):
                diff=ok[j]-ok[b];yy=y[bi];vv=diff[bi];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);good=(n0>0)&(n1>0);ba=.5*((vv*(yy==0)).sum(axis=1)[good]/n0[good]+(vv*(yy==1)).sum(axis=1)[good]/n1[good]);return dict(delta=float(BA(diff,y)),lower=float(np.sort(ba)[int(.05*len(ba))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()))
            v=G[g,te];res=[dict(name=name,ba=float(BA(ok[j],y)),vsLAST=cmp(j,0),vsJOINT=cmp(j,6),vsPAIR=cmp(j,7),vsROT=cmp(j,10),vsLAG=cmp(j,11)) for j,name in enumerate(NAMES)]
            out.append(dict(asset=asset,lo=lo,hi=hi,n=len(y),centerDiff=int(v[:,0].sum()),ageDiff=int(v[:,1].sum()),localResets=int(v[:,2].sum()),jointResets=int(v[:,3].sum()),rotationDiff=int(v[:,4].sum()),localAged=int(v[:,5].sum()),jointAged=int(v[:,6].sum()),youngerLocalAxes=int(v[:,7].sum()),youngerLocalOrigins=int((v[:,7]>0).sum()),train=int(tr.sum()),unused=int(unused.sum()),codes=[int(len(set(K[g,te,j]))) for j in range(len(NAMES))],results=res,oracle=float(BA(ok[:10].any(axis=0),y))))
    return dict(prefix=prefix,fixtures=fixtures,hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
