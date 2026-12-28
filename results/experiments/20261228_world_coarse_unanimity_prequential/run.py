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

def replay(x,z,xx,y,s,mode):
    from collections import deque
    h=deque(zip(x,z));a=np.stack([np.bincount(x[z==q],minlength=s) for q in range(2)]);p=[];checks=0
    for i,(k,v) in enumerate(zip(xx,y)):
        if i%50==0 or i==len(xx)-1:
            b=np.zeros((2,s),dtype=int)
            for u,q in h:b[q,u]+=1
            assert np.array_equal(a,b);checks+=1
        q=(a[:,k]+4/s)/(a.sum(axis=1)+4);p.append(q[1]/q.sum())
        if mode:
            a[v,k]+=1;h.append((k,v))
            if mode==2:u,w=h.popleft();a[w,u]-=1;assert a[w,u]>=0
    return np.array(p),checks
def test():
    n=0
    for bits in product(range(2),repeat=8):
        x=np.array([0,1,1,0,1,0,0,1]);y=np.array(bits);v=y[4:].copy();v[2:]=1-v[2:]
        for mode in range(3):
            p,_=replay(x[:4],y[:4],x[4:],y[4:],2,mode);q,_=replay(x[:4],y[:4],x[4:],v,2,mode);assert np.array_equal(p[:3],q[:3]);n+=1
    return n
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


    coins=['BTC','ETH','XRP','LTC'];out=[];sizes=[2,8,24,56];checks=0;fixtureFeedback=test()
    for g in range(4):
        peers=[i for i in range(4) if i!=g];l=S[g,ix];y=S[g,ix+1];K=4*l+S[peers][:,ix].sum(axis=0)
        own=C[g,ix]+1;peer=C[peers][:,ix].sum(axis=0)+3
        X=np.array([l,K,3*K+own,7*K+peer]);assert all(np.max(x)<s and np.min(x)>=0 for x,s in zip(X,sizes))
        for lo,hi in [(2019,2020),(2020,2022)]:
            tr=tt<stamp(lo);te=(tt>=stamp(lo))&(tt<stamp(hi));yte=y[te];n=len(yte)
            names=[];dd=[];pp=[]
            for mode,name in enumerate(['FIXED','CUMUL','ROLL']):
                p=[]
                for x,s in zip(X,sizes):
                    v,c=replay(x[tr],y[tr],x[te],yte,s,mode);p.append(v);checks+=c
                    if mode==0:assert np.allclose(v,fit(x[tr],y[tr],s)[x[te]],rtol=0,atol=1e-14)
                p=np.array(p);pp.append(p);dec=p>.5;q=dec[1]^((dec[2]!=dec[1])&(dec[3]!=dec[1]));dd.extend([*dec,q]);names.extend([name+'-'+v for v in ['LAST','COUNT','OWN','PEER','UNANIMITY']])
            assert np.array_equal(pp[0][:,0],pp[1][:,0]) and np.array_equal(pp[0][:,0],pp[2][:,0])
            rng=np.random.default_rng(20261228+g*2+lo-2019);ii=((rng.integers(0,n,size=(1000,math.ceil(n/30)))[:,:,None]+np.arange(30))%n).reshape(1000,-1)[:,:n]
            def ba(v):return float((v[yte==0].mean()+v[yte==1].mean())/2)
            def cmp(a,b):
                diff=(a==yte).astype(int)-(b==yte).astype(int);yy=yte[ii];dd=diff[ii];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);m=.5*((dd*(yy==0)).sum(axis=1)[ok]/n0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/n1[ok])
                return dict(delta=ba(diff),lower=float(np.sort(m)[int(.05*len(m))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((a!=b).sum()))
            results=[dict(name=name,ba=ba(dd[i]==yte),vsFixed=cmp(dd[i],dd[i%5]),vsOwnCount=cmp(dd[i],dd[5*(i//5)+1]),vsOwnLAST=cmp(dd[i],dd[5*(i//5)])) for i,name in enumerate(names)]
            out.append(dict(asset=coins[g],lo=lo,hi=hi,n=n,train=int(tr.sum()),classes=np.bincount(yte,minlength=2).tolist(),results=results))
    return dict(fixtures=fixtures,distinct=distinct,fixtureFeedback=fixtureFeedback,recomputes=checks,hashes=HASHES,trim=trim,windows=out)
if __name__=='__main__':print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
