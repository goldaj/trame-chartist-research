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
def counts(x,y,k):
    return np.stack([np.bincount(x[y==i],minlength=k) for i in (0,1)])
def maxba(f):
    n=f.sum(axis=1);assert min(n)>0;return float(np.maximum(f[0]/n[0],f[1]/n[1]).sum()/2)
def witness(f,fallback):
    n=f.sum(axis=1);D=f[1]*n[0]-f[0]*n[1];return np.where(D==0,fallback,D>0).astype(int)
def fixture():
    k=0
    for tup in product(range(4),repeat=6):
        f=np.array(tup).reshape(2,3);n=f.sum(axis=1)
        if min(n)==0:continue
        best=max(sum(f[p,j]/n[p] for j,p in enumerate(w))/2 for w in product((0,1),repeat=3))
        assert abs(best-maxba(f))<1e-12
        z=witness(f,np.array([1,0,1]));assert abs(sum(f[p,j]/n[p] for j,p in enumerate(z))/2-best)<1e-12;k+=1
    return k
def run(roots):
    rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);low,high,c,vol=w.T
    r=np.r_[0,np.log(c[1:]/c[:-1])];amp=np.abs(r);rngv=np.log(high/low);u=np.r_[0,(np.diff(c)>0).astype(int)]
    valid=np.array([t for t in range(33,len(ts)-1) if ts[t+1]-ts[t-33]==34*3600]);tt=ts[valid+1];y=u[valid+1];last=u[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600)
    def key(t):
        word=sum(int(v)<<(7-j) for j,v in enumerate(u[t-7:t+1]))
        assert word%2==u[t]
        a=int(amp[t]>np.median(amp[t-32:t]));v=int(vol[t]>np.median(vol[t-32:t]));g=int(rngv[t]>np.median(rngv[t-32:t]));p=int(c[t]>(high[t]+low[t])/2)
        return [u[t],word,4*word+2*a+v,16*word+8*a+4*v+2*g+p]
    x=np.array([key(t) for t in valid]);sizes=[2,256,1024,4096];names=["LAST","WORD8","WORD8-AV","WORD8-AVRP"]
    fs=[counts(x[tr,j],y[tr],k) for j,k in enumerate(sizes)]
    base=witness(fs[0],np.zeros(2,dtype=int));parents=[np.arange(2),np.arange(256)%2,np.arange(1024)//4%2,np.arange(4096)//16%2]
    models=[witness(f,base[p]) for f,p in zip(fs,parents)]
    trba=[maxba(f) for f in fs];ds=np.stack([m[x[:,j]] for j,m in enumerate(models)])
    for i in range(4):assert abs(trba[i]-.5*sum((ds[i,tr][y[tr]==k]==k).mean() for k in (0,1)))<1e-12
    yy=y[tr].copy();ix0=np.flatnonzero(last[tr]==0);ix1=np.flatnonzero(last[tr]==1);rng=np.random.default_rng(20261228);null=np.zeros((1000,4))
    for k in range(1000):
        z=yy.copy();z[ix0]=rng.permutation(yy[ix0]);z[ix1]=rng.permutation(yy[ix1])
        for j,n in enumerate(sizes):null[k,j]=maxba(counts(x[tr,j],z,n))
    assert np.allclose(null[:,0],trba[0],atol=1e-12,rtol=0)
    cap=[]
    for j,f in enumerate(fs):
        occ=f.sum(axis=0);n=occ.sum();rare=(occ>0)&(occ<=5);gain=trba[j]-trba[0];g=null[:,j]-null[:,0]
        cap.append(dict(name=names[j],size=sizes[j],support=int((occ>0).sum()),rare_cells=int(rare.sum()),rare_origins=int(occ[rare].sum()),train_ba=trba[j],train_flips=int((ds[j,tr]!=ds[0,tr]).sum()),null_med=float(np.median(null[:,j])),null_q95=float(np.quantile(null[:,j],.95)),null_exceeds=float((null[:,j]>=trba[j]-1e-12).mean()),null_gain_fraction=float(np.median(g)/gain) if gain>0 else None))
    out=[]
    for j,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        sel=(tt>=lo)&(tt<hi);z=y[sel];dd=ds[:,sel];t=tt[sel];k=len(t);assert np.all(np.diff(t)==3600)
        rng=np.random.default_rng(20261228+j);ix=((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        def cmp(a,b):
            diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];v=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((v*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(v*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==c)).sum()) for c in (0,1)],harms=[int(((diff==-1)&(z==c)).sum()) for c in (0,1)],flips=int((a!=b).sum()))
        out.append(dict(name=name,n=k,classes=[int((z==a).sum()) for a in (0,1)],results=[dict(name=n,ba=ba(dd[i]==z),raw=float((dd[i]==z).mean()),unseen=int((fs[i].sum(axis=0)[x[sel,i]]==0).sum()),vsLAST=cmp(dd[i],dd[0]),vsWORD=cmp(dd[i],dd[1])) for i,n in enumerate(names)]))
    return dict(fixtures=fixture(),hashes=HASHES,train=int(len(tr)),capacity=cap,null_replays=1000,windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
