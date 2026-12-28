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



def moment_fit(seq,k):
    mu=float(np.mean(seq));q=np.array(seq)-mu;n=len(q)
    g=np.array([np.dot(q[i:],q[:n-i])/n for i in range(k+1)])
    T=g[np.abs(np.arange(k)[:,None]-np.arange(k)[None,:])]
    assert np.min(np.linalg.eigvalsh(T))>=-1e-12
    return mu,np.linalg.solve(T+.01*np.eye(k),g[1:])
def balanced_fit(x,y):
    prior=np.bincount(y,minlength=2);w=.5/prior[y];a=np.c_[np.ones(len(x)),x];reg=np.diag([0]+[.01]*x.shape[1])
    return np.linalg.solve(a.T@(w[:,None]*a)+reg,a.T@(w*y))
def bal(p,prior):
    p=np.clip(p,1e-12,1-1e-12);a=p/prior;b=(1-p)/(1-prior);return a/(a+b)
def check_linear(b,w):
    from itertools import product
    s0=b+sum(min(0,x) for x in w[1:]);s1=b+sum(max(0,x) for x in w[1:])
    # Range of margin at x0=0 and x0=1; last-only inversion iff lower0>0 and upper1<=0.
    inverse=s0>0 and s1+w[0]<=0;persist=s1<=0 and s0+w[0]>0
    vals=[]
    for q in product((0,1),repeat=len(w)):
        vals.append((q,int(b+sum(x*y for x,y in zip(w,q))>0)))
    assert inverse==all(d==1-q[0] for q,d in vals)
    assert persist==all(d==q[0] for q,d in vals)
    return dict(inverse=bool(inverse),persist=bool(persist),diff_inverse=sum(d!=1-q[0] for q,d in vals),diff_persist=sum(d!=q[0] for q,d in vals)),vals
def run(roots):
    from itertools import product
    fixtures=0
    for b in (-2,-1,0,1,2):
        for w in product((-2,-1,0,1,2),repeat=4):
            check_linear(b,w);fixtures+=1
    rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);c=w[:,2];u=np.r_[0,(np.diff(c)>0).astype(int)]
    valid=np.array([t for t in range(10,len(ts)-1) if ts[t+1]-ts[t-10]==11*3600]);tt=ts[valid+1];y=u[valid+1];last=u[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600);seq=y[tr]
    a=np.array([u[t-7:t+1][::-1] for t in valid],dtype=float)
    f=np.stack([np.bincount(last[tr[y[tr]==cls]],minlength=2)+2.0 for cls in range(2)]);f/=f.sum(axis=1,keepdims=True)
    ref=(f[1]/f.sum(axis=0))>.5;assert ref[0]!=ref[1]
    result=[];spec=[]
    for k in (1,3,8):
        mu,coef=moment_fit(seq,k);spec.append((f"AR{k}",-mu*sum(coef),coef))
    for k in (3,8):
        coef=balanced_fit(a[tr,:k],y[tr]);spec.append((f"BAL{k}",coef[0]-.5,coef[1:]))
    mu,coef=moment_fit(seq,8);spec.append(("AR8-REV",-mu*sum(coef),coef[::-1]))
    for name,b,coef in spec:
        k=len(coef);qual,vals=check_linear(b,coef);mask=np.array([d!=int(ref[q[0]]) for q,d in vals],dtype=int)
        # Compare theoretical corner enumeration with model evaluated at all historical rows.
        idx=(a[:,:k]@(2**np.arange(k-1,-1,-1))).astype(int);direct=(b+a[:,:k]@coef)>0
        assert np.array_equal(mask[idx],direct!=ref[last])
        result.append(dict(name=name,k=k,total_patterns=2**k,patterns_seen_train=len(set(idx[tr])),diff_patterns=int(mask.sum()),dominance=qual,train_changed=int(mask[idx[tr]].sum()),dev_changed=[int(mask[idx[(tt>=lo)&(tt<hi)]].sum()) for lo,hi in [(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]]))
    return dict(fixtures=fixtures,hashes=HASHES,train=int(len(tr)),baseline="inverse" if ref[0] else "persist",results=result)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
