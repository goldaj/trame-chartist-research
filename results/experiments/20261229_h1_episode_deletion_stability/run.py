"""Training-only leave-one-episode decision certificate on H1."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
import numpy as np
import datetime as dt, calendar, hashlib, json, math, sys
from pathlib import Path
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
def read(roots):
    rows={}
    for m,h in HASHES.items():
        y,mo=map(int,m.split("-"));root=roots[3 if y==2019 else 0 if mo<=6 else 1 if mo<=9 else 2]
        raw=(Path(root)/(m+".json")).read_bytes();assert hashlib.sha256(raw).hexdigest()==h,m
        data=json.loads(raw)["data"];assert data["pair"]=="BTC/USD"
        a=data["ohlc"];start=int(dt.datetime(y,mo,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,mo)[1]*24
        assert len(a)==n
        for i,z in enumerate(a):
            t=int(z["timestamp"]);assert t==start+i*3600 and t not in rows
            o,hi,lo,c,v=[float(z[k]) for k in ("open","high","low","close","volume")];assert all(map(math.isfinite,(o,hi,lo,c,v))) and 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0
            from decimal import Decimal
            vals=[Decimal(str(z[k]))*100_000_000 for k in ("open","high","low","close")]
            assert all(v==v.to_integral_value() for v in vals)
            rows[t]=(int(vals[3]),int(vals[1]),int(vals[2]),int(vals[0]),Decimal(str(z['volume'])))
    return rows

















from itertools import product
NAMES=["LAST","COUNT","LAST-LEN","LAST-BAG","LAST-ORDER","LAST-LEN-BAG","LAST-FULL","LAST-FULL-ROT","LAST-FULL-LAG"]
SIZES=[2,18,10,8,8,40,160,160,160]
def rank(v,a):return (sum(x<v for x in a)+.5*sum(x==v for x in a))/len(a)
def band(p):return min(2,math.floor(3*p))
def sgn(x):return int(x>0)-int(x<0)
def runs(a):
    r=[]
    for i,x in enumerate(a):
        if not i or x!=a[i-1]:r.append([i])
        else:r[-1].append(i)
    return r
def order(v):return sgn(sum(sgn(v[j]-v[i]) for i in range(len(v)) for j in range(i+1,len(v))))+1
def pack(a,v):
    r=runs(a)
    if len(r)<3:return (0,0,0,0,())
    ix=r[-2];w=[v[k] for k in ix];rw=w[1:]+w[:1];assert sorted(w)==sorted(rw)
    return min(4,len(w)),1+band(sum(w)/(2*len(w))),1+order(w),1+order(rw),tuple(ix)
def feature(z,i):
    def get(t):
        a=[int(z[k][0]>z[k-1][0]) for k in range(t-11,t+1)]
        v=[band(rank(z[k][4],[u[4] for u in z[k-16:k]])) for k in range(t-11,t+1)]
        return a,pack(a,v)
    a,(l,b,o,r,ix)=get(i);_,(ll,lb,lo,lr,lix)=get(i-7);last=a[-1]
    full=16*l+4*b+o;rot=16*l+4*b+r;lag=16*ll+4*lb+lo
    return (last,9*last+sum(a[-8:]),5*last+l,4*last+b,4*last+o,20*last+4*l+b,80*last+full,80*last+rot,80*last+lag),int(bool(ix)),int(o!=r),(i-11+ix[-1] if ix else -1)
def check():
    n=0
    for a in product(range(2),repeat=12):
        l,b,o,r,ix=pack(a,[i%3 for i in range(12)])
        assert bool(ix)==(len(runs(a))>=3)
        if ix:assert ix[0]>0 and ix[-1]<11;assert a[ix[0]-1]!=a[ix[0]] and a[ix[-1]]!=a[ix[-1]+1]
        n+=1
    for w in product(range(3),repeat=4):assert sorted(w)==sorted(w[1:]+w[:1]);n+=1
    assert order([0,1,2])!=order([1,2,0])
    return n+1

from collections import Counter
FAMILIES=[(0,"LAST"),(1,"COUNT"),(5,"LEN-BAG"),(6,"FULL"),(7,"ROT")]
MODES=["ORIGIN","EPISODE","NORMALIZED","SHRINK"]
def weights(y,g):
    cnt=Counter(g.tolist());raw=np.ones(len(y));ep=np.array([1/cnt[v] for v in g]);n=ep.copy();sh=raw.copy()
    for c in (0,1):
        m=y==c;n[m]*=m.sum()/ep[m].sum();sh[m]*=ep[m].sum()/m.sum()
        assert abs(n[m].sum()-m.sum())<1e-8 and abs(sh[m].sum()-ep[m].sum())<1e-8
    for v in cnt:assert abs(ep[g==v].sum()-1)<1e-10
    return [raw,ep,n,sh]
def fit(x,y,k,w):
    f=np.array([np.bincount(x[y==q],weights=w[y==q],minlength=k)+4/k for q in (0,1)]);f/=f.sum(axis=1)[:,None];return f[1]/f.sum(axis=0)
def ba(v,y):return .5*(v[...,y==0].mean(axis=-1)+v[...,y==1].mean(axis=-1))
def run(roots):
    rows=read(roots);ts=sorted(rows);stamp=lambda a,b:int(dt.datetime(a,b,1,tzinfo=dt.timezone.utc).timestamp())
    segments=[];seg=[]
    for t in ts:
        if seg and t-seg[-1]!=3600:segments.append(seg);seg=[]
        seg.append(t)
    if seg:segments.append(seg)
    fix=0;bases=[]
    for seg in segments:
        z=[rows[t] for t in seg]
        for i in range(128,len(seg)-1):
            k,v,rv,ep=feature(z,i);assert all(0<=x<s for x,s in zip(k,SIZES))
            if i%31==0:assert (k,v,rv,ep)==feature(z[:i+1],i);fix+=1
            assert -1<=ep<i
            g=seg[ep] if ep>=0 else -seg[i]
            bases.append((seg[i+1],int(z[i+1][0]>z[i][0]),g,*k))
    fixture=check();w=weights(np.array([0,1,1,0]),np.array([2,2,2,3]));assert np.allclose(w[1],[1/3,1/3,1/3,1]);fixture+=1
    A=np.array(bases);T=A[:,0];Y=A[:,1];G=A[:,2];K=A[:,3:]
    tr=T<stamp(2018,7);unused=(T>=stamp(2018,7))&(T<stamp(2019,1));ww=weights(Y[tr],G[tr]);groups=Counter(G[tr].tolist())
    prob=[];names=[];details={}
    base=fit(K[tr,0],Y[tr],2,ww[0])[K[:,0]]>.5
    def add(name,d):names.append(name);prob.append(d)
    add("LAST",base)
    for j,fam in FAMILIES[1:]:
        x=K[tr,j];y=Y[tr];g=G[tr];size=SIZES[j]
        m=fit(x,y,size,ww[0]);f=m>.5
        a=np.array([np.bincount(x[y==q],minlength=size) for q in (0,1)])
        gu,inverse=np.unique(g,return_inverse=True)
        counts=np.zeros((len(gu),2,size),dtype=int)
        np.add.at(counts,(inverse,y,x),1)
        assert np.array_equal(counts.sum(axis=0),a)
        def stable(delcounts):
            left=a[None,:,:]-delcounts
            assert np.min(left)>=0
            freq=left+4/size
            freq/=freq.sum(axis=2)[:,:,None]
            pred=freq[:,1,:]>freq[:,0,:]
            return np.all(pred==f,axis=0)
        single=np.zeros((2*size,2,size),dtype=int)
        for q in (0,1):
            for k in range(size):
                if a[q,k]>0:single[q*size+k,q,k]=1
        s=stable(single);e=stable(counts)
        for ix in [0,len(gu)//2,len(gu)-1]:
            keep=inverse!=ix
            f2=fit(x[keep],y[keep],size,np.ones(keep.sum()))>.5
            z=a-counts[ix];p=z+4/size;p/=p.sum(axis=1)[:,None]
            assert np.array_equal(f2,p[1]>p[0])
            fixture+=1
        raw=f[K[:,j]]
        supported=(a.sum(axis=0)>0)[K[:,j]]
        sg=s[K[:,j]] & supported
        eg=e[K[:,j]] & supported
        add(fam+"-RAW",raw)
        add(fam+"-SINGLE",np.where(sg,raw,base))
        add(fam+"-EPISODE",np.where(eg,raw,base))
        add(fam+"-BOTH",np.where(sg&eg,raw,base))
        details[fam]=dict(observed=int((a.sum(axis=0)>0).sum()),stableSingle=int((s&(a.sum(axis=0)>0)).sum()),stableEpisode=int((e&(a.sum(axis=0)>0)).sum()),stableBoth=int((s&e&(a.sum(axis=0)>0)).sum()))
    D=np.stack(prob);out=[]
    for k,(lo,hi) in enumerate([(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]):
        te=(T>=lo)&(T<hi);y=Y[te];d=D[:,te];n=len(y);ok=(d==y[None,:]).astype(int)
        rng=np.random.default_rng(20261229+k);ix=((rng.integers(0,n,(1000,math.ceil(n/24)))[:,:,None]+np.arange(24))%n).reshape(1000,-1)[:,:n]
        res=[]
        for j,name in enumerate(names):
            def cmp(b):
                diff=ok[j]-ok[b];yy=y[ix];dd=diff[ix];cnt0=(yy==0).sum(axis=1);cnt1=(yy==1).sum(axis=1)
                vals=.5*((dd*(yy==0)).sum(axis=1)/cnt0+(dd*(yy==1)).sum(axis=1)/cnt1)
                return dict(delta=float(ba(diff,y)),lower=float(np.sort(vals)[int(.05*len(vals))]),repairs=int((diff==1).sum()),harms=int((diff==-1).sum()),flips=int((d[j]!=d[b]).sum()))
            res.append(dict(name=name,ba=float(ba(ok[j],y)),vsLAST=cmp(0),vsRAW=cmp(0 if j==0 else 1+((j-1)//4)*4),vsROT=cmp(0 if j==0 else 13+(j-1)%4)))
        out.append(dict(window=['2019AugSep','2019NovDec'][k],n=n,results=res))
    return dict(prefix=fix,fixtures=fixture,hashes=HASHES,train=int(tr.sum()),unused=int(unused.sum()),groups=len(groups),repeated=sum(v>1 for v in groups.values()),maxRepeat=max(groups.values()),details=details,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
