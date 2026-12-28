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



def fit(k,x,y):
    from itertools import product
    n0=int((y==0).sum());n1=int((y==1).sum())
    a=np.bincount(x[y==0],minlength=2**k);b=np.bincount(x[y==1],minlength=2**k)
    zero=n1*a;one=n0*b;lookup=(one>zero).astype(int);opt=int(np.maximum(zero,one).sum())
    words=np.array(list(product((-1,1),repeat=k)),dtype=int);seen=set();best=None;score=-1;cost=None;raw=0
    for tup in product(range(-2,3),repeat=k+1):
        d=(tup[0]+words@np.array(tup[1:])>0).astype(int);signature=sum(int(v)<<i for i,v in enumerate(d));raw+=1
        # Keep tie-break minimum weight L1 EVEN if equal signature is repeated.
        v=int(np.where(d==1,one,zero).sum());L=sum(abs(z) for z in tup)
        if v>score or (v==score and L<cost):
            score=v;cost=L;best=d
        seen.add(signature)
    assert score<=opt
    return lookup,best,dict(k=k,raw_candidates=raw,unique_signatures=len(seen),train_optimum_lookup=opt/(2*n0*n1),train_optimum_restricted=score/(2*n0*n1))
def run(roots):
    from itertools import product
    # Compare class-weighted cell optimum to brute force all 16 binary rules on a two-bit fixture.
    fixtures=0
    for z in product(range(3),repeat=8):
        a=np.array(z[:4]);b=np.array(z[4:]);n0=int(a.sum());n1=int(b.sum())
        if not n0 or not n1:continue
        one=n0*b;zero=n1*a;mx=max(int(np.where(np.array(d)==1,one,zero).sum()) for d in product((0,1),repeat=4))
        assert mx==int(np.maximum(zero,one).sum());fixtures+=1
    rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);c=w[:,2];u=np.r_[0,(np.diff(c)>0).astype(int)]
    valid=np.array([t for t in range(10,len(ts)-1) if ts[t+1]-ts[t-10]==11*3600]);tt=ts[valid+1];y=u[valid+1];last=u[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600)
    words=np.array([u[t-7:t+1][::-1] for t in valid],dtype=int)
    f=np.stack([np.bincount(last[tr[y[tr]==cls]],minlength=2)+2.0 for cls in range(2)]);f/=f.sum(axis=1,keepdims=True)
    ref=(f[1]/f.sum(axis=0))>.5;assert ref[0]!=ref[1]
    names=["LAST","LOOKUP3","INT3","LOOKUP5","INT5","LOOKUP8"];ds=[ref[last]];search=[]
    for k in (3,5,8):
        idx=words[:,:k]@(2**np.arange(k-1,-1,-1));a=np.bincount(idx[tr[y[tr]==0]],minlength=2**k);b=np.bincount(idx[tr[y[tr]==1]],minlength=2**k);n0=int(a.sum());n1=int(b.sum())
        l=(n0*b>n1*a).astype(int);base=ref[np.arange(2**k)//(2**(k-1))]
        if k<8:
            l2,d,info=fit(k,idx[tr],y[tr]);assert np.array_equal(l,l2);ds.extend([l[idx],d[idx]]);info.update(lookup_diff_patterns=int((l!=base).sum()),restricted_diff_patterns=int((d!=base).sum()),lookup_vs_int_patterns=int((l!=d).sum()));search.append(info)
        else:
            ds.append(l[idx]);search.append(dict(k=k,train_optimum_lookup=float(np.maximum(n1*a,n0*b).sum()/(2*n0*n1)),lookup_diff_patterns=int((l!=base).sum()),patterns_seen=int(len(set(idx[tr])))))
    ds=np.array(ds);out=[]
    for j,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        sel=(tt>=lo)&(tt<hi);z=y[sel];dd=ds[:,sel];t=tt[sel];k=len(t);assert np.all(np.diff(t)==3600)
        rng=np.random.default_rng(20261228+j);ix=((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        def cmp(a,b):
            diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];v=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((v*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(v*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==c)).sum()) for c in (0,1)],harms=[int(((diff==-1)&(z==c)).sum()) for c in (0,1)],flips=int((a!=b).sum()))
        out.append(dict(name=name,n=k,classes=[int((z==a).sum()) for a in (0,1)],results=[dict(name=n,ba=ba(dd[i]==z),raw=float((dd[i]==z).mean()),vsLAST=cmp(dd[i],dd[0])) for i,n in enumerate(names)]))
    return dict(fixtures=fixtures,hashes=HASHES,train=int(len(tr)),search=search,train_LAST_ba=float(.5*((ds[0,tr][y[tr]==0]==0).mean()+(ds[0,tr][y[tr]==1]==1).mean())),windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
