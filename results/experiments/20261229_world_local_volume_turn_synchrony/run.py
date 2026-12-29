"""Four-week same-weekday peer sign recurrence."""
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







NAMES=["LAST","COUNT8","PEER","OWNAGE","PEER-RECENT","SAME","NEAR","OLDER","SAME-SIGN","TROUGH-SAME","REV-SAME","JOINT-SAME"]
SIZES=[2,18,8,18,8,8,8,8,14,8,8,32]
def leng(v,peak=True):
    for j in range(6,0,-1):
        if (v[j]>v[j-1] and v[j]>v[j+1]) if peak else (v[j]<v[j-1] and v[j]<v[j+1]):return 7-j
    return 8
def masks(a,peers):
    same=[a<8 and p<8 and p==a for p in peers];near=[a<8 and p<8 and abs(p-a)<=1 for p in peers];older=[a<8 and p<8 and p>a for p in peers]
    assert all(not x or y for x,y in zip(same,near))
    return same,near,older
def fixtures():
    n=0
    for a,*p in product((1,2,3,4,5,6,8),repeat=4):
        m=masks(a,p);r=masks(a,p[::-1]);assert all(sum(x)==sum(y) for x,y in zip(m,r))
        if a==8:assert not any(map(any,m))
        n+=1
    return n
def feature(S,D,g,i,peers):
    s=int(S[g,i]);own8=int(S[g,i-7:i+1].sum());pc=int(S[peers,i].sum())
    raw=[D[z,i-7:i+1,4] for z in range(4)]
    p=[leng(v) for v in raw];t=[leng(v,False) for v in raw];r=[leng(v[::-1]) for v in raw]
    q=[p[z] for z in peers];same,near,old=masks(p[g],q);m=sum(same);recent=sum(z<=2 for z in q)
    ss=sum((2*int(S[z,i])-1)*int(flag) for z,flag in zip(peers,same))
    ts=sum(masks(t[g],[t[z] for z in peers])[0]);rs=sum(masks(r[g],[r[z] for z in peers])[0])
    return [s,9*s+own8,4*s+pc,9*s+p[g],4*s+recent,4*s+m,4*s+sum(near),4*s+sum(old),7*s+3+ss,4*s+ts,4*s+rs,16*s+4*pc+m]
def run(roots):
    ts,d,trim=read(roots);stamp=lambda y,m=1:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    S=np.zeros((4,len(ts)),dtype=int);S[:,1:]=(d[:,1:,0]>d[:,:-1,0]).astype(int)
    ix=np.arange(32,len(ts)-1);T=ts[ix+1];tr=T<stamp(2018,7);R=(T>=stamp(2018,7))&(T<stamp(2019))
    out=[];prefix=0
    for g,asset in enumerate(["BTC","ETH","XRP","LTC"]):
        peers=[i for i in range(4) if i!=g];Y=S[g,ix+1];ks=[]
        for i in ix:
            k=feature(S,d,g,i,peers);assert all(0<=v<m for v,m in zip(k,SIZES))
            if i%31==0:
                assert k==feature(S[:,:i+1],d[:,:i+1],g,i,peers)==feature(S,d,g,i,peers[::-1]);prefix+=1
            ks.append(k)
        K=np.array(ks);prob=np.column_stack([fit(K[tr,j],Y[tr],sz)[K[:,j]] for j,sz in enumerate(SIZES)])
        dd=(prob>.5).astype(int)
        for k,(lo,hi) in enumerate([(2019,2020),(2020,2022)]):
            te=(T>=stamp(lo))&(T<stamp(hi));y=Y[te];a=dd[te];n=len(y)
            rng=np.random.default_rng(20261229+g*2+k);bi=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            def BA(v):return float((v[y==0].mean()+v[y==1].mean())/2)
            def delta(a,b):
                v=(a==y).astype(int)-(b==y).astype(int);yy=y[bi];vv=v[bi];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);ba=.5*((vv*(yy==0)).sum(axis=1)[ok]/n0[ok]+(vv*(yy==1)).sum(axis=1)[ok]/n1[ok]);return dict(delta=BA(v),lower=float(np.sort(ba)[int(.05*len(ba))]),repairs=int((v==1).sum()),harms=int((v==-1).sum()),flips=int((a!=b).sum()))
            out.append(dict(asset=asset,lo=lo,hi=hi,n=n,baseTrain=int(tr.sum()),unused=int(R.sum()),sameActive=int((K[te,5]%4>0).sum()),differentTrough=int((K[te,5]!=K[te,9]).sum()),differentReverse=int((K[te,5]!=K[te,10]).sum()),results=[dict(name=name,ba=BA(a[:,j]==y),vsLAST=delta(a[:,j],a[:,0]),vsCOUNT=delta(a[:,j],a[:,1]),vsPEER=delta(a[:,j],a[:,2]),vsOWNAGE=delta(a[:,j],a[:,3]),vsTROUGH=delta(a[:,j],a[:,9]),vsREV=delta(a[:,j],a[:,10])) for j,name in enumerate(NAMES)]))
    return dict(prefix=prefix,synthetic=fixtures(),hashes=HASHES,trim=trim,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
