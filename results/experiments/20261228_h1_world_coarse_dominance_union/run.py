"""H1 world coarse dominance unanimity, three qualified Bitstamp USD assets."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
import numpy as np
import datetime as dt, calendar, hashlib, json, math, sys
from pathlib import Path
from fractions import Fraction
HASHES={
"2018-01":"007da2f49530adc43801bb53ea8965a80b2ec1e8cd6bd140a719bc86e8233d31",
"2018-02":"ebbca787208c4243d878d4e07c41ac4556ea3e5f58fa42bfc12672482a2e27be",
"2018-03":"74b794d2f2221925d3f62094b67de75989acd02a9094a027d7e69e253e35de0d",
"2018-04":"4922175b5b1702a71f4a15753ffe638d163f737c5878f7a9d2fe8923112d28d4",
"2018-05":"f8cd754629a336a713d871d752b9cd574d7871d8991c61d2ae4d73a7c205b5b9",
"2018-06":"cbbfcf080e1476ee9d88694774363b3b4ef428dec42e31102ca64ea3c5b4c31a",
"2018-07":"04a693658b7e06e172afebf06f31444c853688a0dd93193a05913c52f40d50fe",
"2018-08":"44512d29913715dbe653215516c27f162e7417f81450d0a96f3a47eeb6ff091b",
"2018-09":"262158769c85b18d66631cd40c3226fcedb4cdf5e1033b967f79f3d542d4da77",
"2018-10":"afe267689c5e5fe8dc683054a181439ffa6fb6730b26336bd9a3d48b5ed8d025",
"2018-11":"26956a649a77f091cf508f07c6c2640f3c640b78bf9730ae4aabef67a2d941da",
"2018-12":"a0cf4660c1a27fb54e7418bc72b32dcf226f91fee1b20d4af1e128a01bddfc15",
"2019-08":"221616f07d96e6a377e2e45422ede816bef930b075652a043e9f7523b99fb121",
"2019-09":"5d8dd5bac7ca82534f7de3f4303922843397bb3f8db2d7882eaed4d381f6cd2d",
"2019-11":"5fe3f9dbb257dd5e33e3a9a0f1f8c162dea3fd08bb4dad882d5bfb78e53997fd",
"2019-12":"ff3a4e886c00c7b72d98a1ff74a7656996a416a27ceb50e6e33fc882a3e84d79"}
MONTHS=["2019-08","2019-09","2019-11","2019-12"]
H={"BTC":{m:HASHES[m] for m in MONTHS},"LTC":dict(zip(MONTHS,["baa0f06a3a36976f0e9a54809f30460cffdabb6df4974d21bedb522cdaf9023b","36dd5d174dc1b58ecfbb657b2d7e559b5498fa2da63a094b5447e8d4e6306dac","0059645573760d4b0abf8f996dadfa2e7d61cc87d1a81cef239e3a6161a7dbd9","a50272c8e98d905d327b9ab5c9f705beb78b64285c8d2841f90f1192a8a49497"]))}
H["ETH"]={"2019-08":"abea507410fc259e2fbfdf2c792da56a288ecfbb27abd430458f37af6b98442d","2019-09":"f7fc2ce03792f4d4a1f565013f07eb3af05bbfabec669ebeeee9b119fe616d14","2019-11":"e69d3ed044f8995de15c22f639368c02715673b4d164487f0e21dce5a45d12a1","2019-12":"1556ea3774b4cf9c27a9e165e88af632a7888b9de514fcb0a591ded94cf89ccd"}
def read(roots):
    ts=[];vals=[]
    for i,asset in enumerate(["BTC","LTC","ETH"]):
        days=[];v=[]
        for m in MONTHS:
            y,mo=map(int,m.split("-"));raw=(Path(roots[i])/(m+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==H[asset][m];a=json.loads(raw)["data"];assert a["pair"]==asset+"/USD"
            start=int(dt.datetime(y,mo,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,mo)[1]*24;assert len(a["ohlc"])==n
            for j,row in enumerate(a["ohlc"]):
                t=int(row["timestamp"]);assert t==start+j*3600
                o,h,l,c,vol=[float(row[k]) for k in ("open","high","low","close","volume")];assert 0<l<=min(o,c)<=max(o,c)<=h and vol>=0 and all(map(math.isfinite,(o,h,l,c,vol)))
                days.append(t);v.append([Fraction(row[k]) for k in ('close','high','low','open')])
        if i==0:ts=days
        else:assert ts==days
        vals.append(v)
    return np.array(ts),np.array(vals,dtype=object)


from itertools import product,combinations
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
    prefix_checks=0
    for w in product(range(-3,4),repeat=5):
        a=[(sign(r),abs(r)) for r in w];B=T=0;seen=[]
        for sa,qa in a:
            for sb,qb in seen:
                if sa*sb<0:
                    B+=sa*sign(qa-qb);T+=int(qa==qb)
            seen.append((sa,qa))
            assert (B,T)==dom(seen)
            prefix_checks+=1
    ts,d=read(roots);c=d[:,:,0];S=np.zeros((3,len(ts)),dtype=int);S[:,1:]=(c[:,1:]>c[:,:-1]).astype(int)
    A=np.zeros_like(S);C=A.copy();E=A.copy()
    edges=np.r_[0,np.flatnonzero(np.diff(ts)!=3600)+1,len(ts)]
    for i in range(3):
        for lo,hi in zip(edges[:-1],edges[1:]):
            R=(c[i,lo+1:hi]-c[i,lo:hi-1])/c[i,lo:hi-1];z=[]
            for t in range(16,len(R)):
                prev=sorted(abs(x) for x in R[t-16:t]);md=(prev[7]+prev[8])/2
                q=min(3,int(abs(R[t])/md)) if md>0 else 3
                z.append((sign(R[t]),q))
                if len(z)>=6:
                    p=z[-6:];A[i,lo+t+1]=robust(p);C[i,lo+t+1]=sign(dom(p)[0]);E[i,lo+t+1]=sign(dom([(sign(x),abs(x)) for x in R[t-5:t+1]])[0])
    ix=np.array([t for t in range(34,len(ts)-1) if ts[t+1]-ts[t-34]==35*3600]);tt=ts[ix+1];start=int(dt.datetime(2019,11,1,tzinfo=dt.timezone.utc).timestamp());tr=tt<start;te=~tr
    out=[]
    names=['LAST','COUNT','OWN-ROB','OWN-COARSE','OWN-EXACT','PEER-ROB','PEER-COARSE','PEER-EXACT','PEER-LAG','JOINT-ROB','JOINT-COARSE','JOINT-LAG','UNION','UNANIMITY']
    sizes=[2,6,18,18,18,30,30,30,30,90,90,90]
    for g,asset in enumerate(['BTC','LTC','ETH']):
        peers=[i for i in range(3) if i!=g];l=S[g,ix];y=S[g,ix+1];K=3*l+S[peers][:,ix].sum(axis=0)
        p=A[peers][:,ix].sum(axis=0)+2;u=C[peers][:,ix].sum(axis=0)+2;net=E[peers][:,ix].sum(axis=0)+2;lag=A[peers][:,ix-1].sum(axis=0)+2
        a=A[g,ix]+1;b=C[g,ix]+1;z=E[g,ix]+1
        X=[l,K,3*K+a,3*K+b,3*K+z,5*K+p,5*K+u,5*K+net,5*K+lag,15*K+3*p+a,15*K+3*u+b,15*K+3*lag+a]
        assert all(np.max(x)<s and np.min(x)>=0 for x,s in zip(X,sizes))
        yte=y[te];n=len(yte)
        prob=[fit(x[tr],y[tr],s)[x[te]] for x,s in zip(X,sizes)];dec=np.array(prob)>.5
        base=dec[1]; own=dec[3]!=base; peer=dec[6]!=base;union=own|peer;both=own&peer
        dec=np.vstack([dec,base^union,base^both]);assert np.all(dec[-1]==np.where(both,dec[3],base))
        rng=np.random.default_rng(20261228+g);ii=((rng.integers(0,n,size=(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        def ba(v):return float((v[yte==0].mean()+v[yte==1].mean())/2)
        def cmp(a,b):
            diff=(a==yte).astype(int)-(b==yte).astype(int);yy=yte[ii];dd=diff[ii];n0=(yy==0).sum(axis=1);n1=(yy==1).sum(axis=1);ok=(n0>0)&(n1>0);m=.5*((dd*(yy==0)).sum(axis=1)[ok]/n0[ok]+(dd*(yy==1)).sum(axis=1)[ok]/n1[ok])
            return dict(delta=ba(diff),lower=float(np.sort(m)[int(.05*len(m))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((a!=b).sum()))
        out.append(dict(asset=asset,train=int(tr.sum()),n=n,classes=np.bincount(yte,minlength=2).tolist(),oracle_union=ba((base==yte)|(union&(base!=yte))),groups={k:int(v.sum()) for k,v in dict(own_only=own&~peer,peer_only=peer&~own,both=both,neither=~union).items()},results=[dict(name=name,ba=ba(dec[i]==yte),vsLAST=cmp(dec[i],dec[0]),vsCOUNT=cmp(dec[i],base)) for i,name in enumerate(names)]))
    return dict(fixtures=fixtures,distinct=distinct,prefix_checks=prefix_checks,hashes=H,windows=out)
if __name__=='__main__':print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
