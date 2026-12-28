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
            rows[t]=c
    return rows



def fields(w):
    u=(w[-1]>w[:-1][::-1]).astype(int);n=int(u.sum());turn=int((u[1:]!=u[:-1]).sum())
    run=1
    while run<8 and u[run]==u[0]:run+=1
    rot=np.r_[u[0],u[2:],u[1]];rt=int((rot[1:]!=rot[:-1]).sum());rr=1
    while rr<8 and rot[rr]==rot[0]:rr+=1
    return n,turn,run,rt,rr
def run(roots):
    from itertools import product
    rows=read(roots);ts=np.array(sorted(rows));c=np.array([rows[t] for t in ts]);u=np.r_[0,(np.diff(c)>0).astype(int)]
    valid=np.array([t for t in range(9,len(ts)-1) if ts[t+1]-ts[t-9]==10*3600]);tt=ts[valid+1];y=u[valid+1];last=u[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600)
    w=np.array([c[t-8:t+1] for t in valid]);lagw=np.array([c[t-9:t] for t in valid])
    a=np.array([fields(v) for v in w]);b=np.array([fields(v) for v in lagw]);bag=np.sum(np.diff(w,axis=1)>0,axis=1)
    names=["LAST","BAG","RANK","TURN","RUN","JOINT","ROT","LAG"];sizes=[2,18,18,16,16,128,128,128]
    x=np.stack([last,9*last+bag,9*last+a[:,0],8*last+a[:,1],8*last+a[:,2]-1,64*last+8*a[:,1]+a[:,2]-1,64*last+8*a[:,3]+a[:,4]-1,64*last+8*b[:,1]+b[:,2]-1],axis=1)
    fixtures=0
    for z in product((-1,1),repeat=8):
        v=np.r_[0,np.cumsum(z)];f=fields(v);assert f==fields(3*v+7) and f[0]==int((v[:-1]<v[-1]).sum());fixtures+=1
    ps=[]
    for j,k in enumerate(sizes):
        f=np.stack([np.bincount(x[tr[y[tr]==cls],j],minlength=k)+4/k for cls in range(2)]);f/=f.sum(axis=1,keepdims=True)
        p=f[1]/f.sum(axis=0);ps.append(p[x[:,j]])
    ps=np.array(ps);ds=ps>.5
    # Reuse the exact fits, only aggregate paired contributions; no predictions exported.
    win=[]
    for lo,hi in [(stamp(2019,8),stamp(2019,10)),(stamp(2019,11),stamp(2020,1))]:
        sel=(tt>=lo)&(tt<hi);z=y[sel];dd=ds[:,sel];t=tt[sel];assert len(z)==1454 and np.all(np.diff(t)==3600)
        dif=(dd[1:]==z).astype(int)-(dd[0]==z).astype(int)
        weights=np.where(z==0,.5/np.sum(z==0),.5/np.sum(z==1))
        win.append(dif*weights)
    obs=np.vstack([q.sum(axis=1) for q in win]);obsmin=np.min(obs,axis=0);observed=float(np.max(obsmin))
    # Verify original metric aggregate, not a new selected score.
    assert abs(obs[0,4]-0.01064015151515145)<1e-12
    assert abs(obs[1,4]-0.0065546472903421)<1e-12
    outputs=[]
    for L in (24,168):
        rng=np.random.default_rng(20261228+L);sims=[];blocks=[];checks=0
        for q in win:
            b=np.array([q[:,i:i+L].sum(axis=1) for i in range(0,q.shape[1],L)])
            assert np.allclose(b.sum(axis=0),q.sum(axis=1),rtol=0,atol=1e-12)
            signs=rng.choice((-1,1),size=(10000,len(b)));s=signs@b
            # Duplicate menu column must not change family max for common signs.
            assert np.array_equal(np.maximum(s.max(axis=1),s[:,0]),s.max(axis=1));checks+=10000
            sims.append(s);blocks.append(len(b))
        mn=np.minimum(sims[0],sims[1]);mx=mn.max(axis=1)
        p=float((mx>=observed-1e-12).mean())
        outputs.append(dict(block=L,blocks=blocks,checks=checks,max_min_observed=observed,empirical_tail=p,median=float(np.median(mx)),p95=float(np.quantile(mx,.95)),individual_tail=[float((mn[:,j]>=obsmin[j]-1e-12).mean()) for j in range(len(obsmin))]))
    return dict(train=len(tr),fixtures=fixtures,names=names[1:],observed_by_window=obs.tolist(),observed_min_by_arm=obsmin.tolist(),scenarios=outputs)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
