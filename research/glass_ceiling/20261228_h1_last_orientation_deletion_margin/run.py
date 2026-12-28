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
}
def read(roots):
    rows={}
    for m,h in HASHES.items():
        y,mo=map(int,m.split("-"));root=roots[0 if mo<=6 else 1 if mo<=9 else 2]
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
def det(a,s):
    return (a[...,0]+s)*(a[...,3]+s)-(a[...,1]+s)*(a[...,2]+s)
def valid(a):
    return ((a[...,0]+a[...,2])>0)&((a[...,1]+a[...,3])>0)
def arb(a,s):
    d=int(det(a,s));g=int(np.sign(d))
    if not g:return (0,None)
    i,j=(0,3) if g>0 else (1,2)
    cap=lambda i:min(a[i],a[i%2]+a[i%2+2]-1)
    c,e=int(cap(i)),int(cap(j));best=None;strict=None
    for k in range(c+e+1):
        m=[]
        for q in (max(0,k-e),min(k,c)):
            b=a.copy();b[i]-=q;b[j]-=k-q;assert valid(b)
            m.append(g*det(b,s))
        if min(m)<=0 and best is None:best=k
        if min(m)<0:strict=k;break
    return best,strict
def brute(a,s):
    g=int(np.sign(det(a,s)));best=None;strict=None
    for r in product(*(range(int(x)+1) for x in a)):
        b=a-np.array(r);k=sum(r)
        if not valid(b):continue
        d=g*det(b,s)
        if d<=0:best=k if best is None else min(best,k)
        if d<0:strict=k if strict is None else min(strict,k)
    return best,strict
def fixture():
    n=0
    for tup in product(range(5),repeat=4):
        a=np.array(tup)
        if not valid(a):continue
        for s in (0,2):
            if det(a,s)==0:continue
            assert arb(a,s)==brute(a,s),(a,s)
            n+=1
    return n
def blocks(obs,a,s,lower):
    n=len(obs);g=int(np.sign(det(a,s)))
    if not g:return dict(prefix=0,block=0,strict_prefix=None,strict_block=None)
    p=np.vstack([np.zeros((1,4),dtype=np.int64),np.cumsum(np.eye(4,dtype=np.int64)[obs],axis=0)])
    # vectorised prefixes, then scan block lengths in increasing order for both crossing and strict.
    b=a-p[1:n-1];d=g*det(b,s);v=valid(b)
    def first(m):
        z=np.flatnonzero(m);return int(z[0]+1) if z.size else None
    pr=first(v&(d<=0));ps=first(v&(d<0));bl=None;bs=None
    for k in range(max(1,lower[0] if lower[0] is not None else n-1),n-1):
        b=a-(p[k:]-p[:-k]);d=g*det(b,s);v=valid(b)
        if bl is None and np.any(v&(d<=0)):bl=k
        if np.any(v&(d<0)):bs=k;break
    assert bl is None or bl>=lower[0]
    assert bl is None or pr is None or bl<=pr
    assert bs is None or bs>=lower[1]
    assert bs is None or ps is None or bs<=ps
    return dict(prefix=pr,block=bl,strict_prefix=ps,strict_block=bs)
def run(roots):
    fixtures=fixture();rows=read(roots);out=[]
    for q in [0,1,2,3,4]:
        ts=np.array(sorted(t for t in rows if q==0 or (dt.datetime.fromtimestamp(t,dt.timezone.utc).month-1)//3+1==q))
        assert np.all(np.diff(ts)==3600)
        c=np.array([rows[t][2] for t in ts]);u=np.r_[0,(np.diff(c)>0).astype(int)]
        obs=2*u[10:-1]+u[11:];a=np.bincount(obs,minlength=4);n=len(obs)
        for s in (0,2):
            m=arb(a,s);v=blocks(obs,a,s,m)
            out.append(dict(menu=q,n=n,s=s,orientation=int(np.sign(det(a,s))),arbitrary=m[0],strict_arbitrary=m[1],**v))
    return dict(fixtures=fixtures,hashes=HASHES,menus=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
