"""TRAME H1 alphabet transport. Arguments: four directories, frozen native 2018 Q1/2, Q3, Q4, 2019 months."""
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
            rows[t]=(lo,hi,c,v)
    return rows





from itertools import product
ORDER=[6,5,4,3,2,1,0,7,8,9,10]
def N(z):return np.bincount(z,minlength=2)
def choose(y,n,fallback):
    c=N(y);d=c[1]*n[0]-c[0]*n[1];return fallback if d==0 else int(d>0)
def build(x,y,n,fallback,depth=0):
    p=choose(y,n,fallback);t=(p,None,None)
    if depth==len(ORDER):return t
    f=ORDER[depth];a=x[:,f]==0;b=~a
    if min(a.sum(),b.sum())<10:return t
    return (p,f,(build(x[a],y[a],n,p,depth+1),build(x[b],y[b],n,p,depth+1)))
def pred(t,x):
    if t[1] is None:return np.full(len(x),t[0],dtype=int)
    a=x[:,t[1]]==0;out=np.empty(len(x),dtype=int)
    out[a]=pred(t[2][0],x[a]);out[~a]=pred(t[2][1],x[~a]);return out
def leaves(t):return 1 if t[1] is None else sum(map(leaves,t[2]))
def shape(t):return 0 if t[1] is None else (t[1],*(shape(c) for c in t[2]))
def prune(t,x,y):
    if t[1] is None:return t
    a=x[:,t[1]]==0;b=~a;q=(t[0],t[1],(prune(t[2][0],x[a],y[a]),prune(t[2][1],x[b],y[b])))
    d=(pred(q,x)==y).astype(int)-(t[0]==y).astype(int);n=N(y);g=[d[y==c].sum() for c in (0,1)]
    return q if min(n)>=5 and min(g)>=0 and sum(g)>0 else (t[0],None,None)
def refit(t,x,y,n,fallback):
    p=choose(y,n,fallback)
    if t[1] is None:return (p,None,None)
    a=x[:,t[1]]==0;b=~a
    return (p,t[1],(refit(t[2][0],x[a],y[a],n,p),refit(t[2][1],x[b],y[b],n,p)))
def fixture():
    def make(spec):
        ys=[];xs=[]
        for y,b,n in spec:
            a=np.zeros((n,11),dtype=int);a[:,6]=b;xs.extend(a);ys.extend([y]*n)
        return np.array(xs),np.array(ys)
    x,y=make([(0,0,15),(1,0,5),(0,1,5),(1,1,15)]);t=build(x,y,N(y),0);saved=t
    b1,b2,b3,b4=[make(v) for v in [[(0,0,10),(1,1,10)],[(0,1,10),(1,0,10)],[(0,0,5),(1,0,5)],[(0,0,10),(1,1,4)]]]
    ps=[prune(t,*b) for b in (b1,b2,b3,b4)]
    assert [leaves(v) for v in ps]==[2,1,1,1] and t==saved
    xx=np.r_[x,b2[0]];yy=np.r_[y,b2[1]];assert shape(refit(ps[0],xx,yy,N(yy),0))==shape(ps[0])
    checks=5
    for a,b,n0,n1 in product(range(5),range(5),range(1,6),range(1,6)):
        c=choose(np.array([0]*a+[1]*b,dtype=int),[n0,n1],0)
        assert not(b*n0<a*n1 if c else b*n0>a*n1);checks+=1
    return checks

def truncate(t,n):
    if n==0 or t[1] is None:return (t[0],None,None)
    return (t[0],t[1],tuple(truncate(c,n-1) for c in t[2]))
def compare(a,b,z,ix,alpha=.05):
    diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];v=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((v*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(v*(yy==1)).sum(axis=1)[ok]/nn1[ok])
    return dict(delta=float((diff[z==0].mean()+diff[z==1].mean())/2),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(alpha*len(bb))]),repairs=[int(((diff==1)&(z==c)).sum()) for c in (0,1)],harms=[int(((diff==-1)&(z==c)).sum()) for c in (0,1)],flips=int((a!=b).sum()))
def boot(k,seed):
    rng=np.random.default_rng(seed);return ((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
def extra_fixture():
    t=(0,0,((1,None,None),(0,None,None)))
    x=np.array(list(product(range(2),repeat=8)));assert (pred(truncate(t,0),x)==0).all() and (pred(truncate(t,1),x)==pred(t,x)).all()
    z=np.tile([0,1],120);ix=boot(len(z),42);zero=np.zeros(len(z),dtype=int)
    assert compare(z,zero,z,ix,.0125)["lower"]>0
    assert compare(1-z,zero,z,ix,.0125)["lower"]<0
    assert compare(zero,zero,z,ix,.0125)["lower"]==0
    return 515
def run(roots):
    rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);low,high,c,vol=w.T
    r=np.r_[0,np.log(c[1:]/c[:-1])];amp=np.abs(r);rngv=np.log(high/low);u=np.r_[0,(np.diff(c)>0).astype(int)]
    valid=np.array([t for t in range(33,len(ts)-1) if ts[t+1]-ts[t-33]==34*3600]);tt=ts[valid+1];y=u[valid+1];last=u[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600)
    def key(t):
        a=int(amp[t]>np.median(amp[t-32:t]));v=int(vol[t]>np.median(vol[t-32:t]));g=int(rngv[t]>np.median(rngv[t-32:t]));p=int(c[t]>(high[t]+low[t])/2)
        return [*u[t-7:t],a,v,g,p]
    x=np.array([key(t) for t in valid],dtype=int);a=tr[:len(tr)*2//3];b=tr[len(a):]
    def roots(idx):
        return [idx[last[idx]==l] for l in (0,1)]
    def forest(idx):return [build(x[j],y[j],N(y[idx]),0) for j in roots(idx)]
    def lastfit(idx):return np.array([choose(y[j],N(y[idx]),0) for j in roots(idx)])

    lf,la=map(lastfit,(tr,a));full=forest(tr);fa=forest(a)
    def forestpred(fs):
        d=np.empty(len(y),dtype=int)
        for l in (0,1):
            z=last==l;d[z]=pred(fs[l],x[z])
        return d
    depths=[1,2,4,8];ttrees=[[truncate(t,d) for t in fa] for d in depths];z=y[b];ix=boot(len(b),20261228);bd=la[last[b]]
    cal=[dict(depth=d,leaves=sum(map(leaves,f)),**compare(forestpred(f)[b],bd,z,ix,.0125)) for d,f in zip(depths,ttrees)]
    eligible=sorted([row for row in cal if row["lower"]>0 and row["raw_delta"]>=0],key=lambda q:(-q["delta"],q["depth"]))
    d=eligible[0]["depth"] if eligible else 0
    sel=[truncate(t,d) for t in fa];rf=[refit(t,x[j],y[j],N(y[tr]),0) for t,j in zip(sel,roots(tr))]
    assert list(map(shape,sel))==list(map(shape,rf))
    names=["LAST-FULL","LAST-A","FULL-PREFIX","A-PREFIX",*["A-DEPTH"+str(d) for d in depths],"A-SELECTED","REFIT-SELECTED"];ds=np.stack([lf[last],la[last],*map(forestpred,(full,fa,*ttrees,sel,rf))]);out=[]
    for j,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        seli=(tt>=lo)&(tt<hi);z=y[seli];dd=ds[:,seli];t=tt[seli];k=len(t);assert np.all(np.diff(t)==3600)
        ix=boot(k,20261228+j)
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        out.append(dict(name=name,n=k,classes=[int((z==a).sum()) for a in (0,1)],results=[dict(name=n,ba=ba(dd[i]==z),raw=float((dd[i]==z).mean()),vsLAST=compare(dd[i],dd[0],z,ix),vsA=compare(dd[i],dd[1],z,ix)) for i,n in enumerate(names)]))
    return dict(fixtures=extra_fixture(),hashes=HASHES,train=int(len(tr)),A=int(len(a)),B=int(len(b)),selected_depth=d,cal=cal,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
