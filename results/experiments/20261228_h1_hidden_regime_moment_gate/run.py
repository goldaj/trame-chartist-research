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



def moment(seq,k):
    q=np.array(seq,dtype=float);mu=float(q.mean())
    return float(np.mean((q[k:]-mu)*(q[:-k]-mu)))
def gate(seq,mode):
    mu=float(np.mean(seq));c1=moment(seq,1);c2=moment(seq,2);c3=moment(seq,3);vmax=min(mu,1-mu)**2
    if not (0<mu<1 and vmax>0 and c1!=0):return None,"degenerate"
    if mode=="MOM2":
        if c2<=0:return None,"nonpositive lag2"
        lam=c2/c1;v=c1/lam
    else:
        v=vmax;lam=c1/v
    if not (-1<lam<1 and 0<v<=vmax):return None,"infeasible symmetric stationary"
    s=math.sqrt(v);p0=mu-s;p1=mu+s
    if not (0<=p0<=1 and 0<=p1<=1):return None,"emission outside unit interval"
    T=[[(1+lam)/2,(1-lam)/2],[(1-lam)/2,(1+lam)/2]]
    assert abs(v*lam-c1)<1e-12
    if mode=="MOM2":assert abs(v*lam*lam-c2)<1e-12
    return ([.5,.5],T,[[1-p0,p0],[1-p1,p1]]),"feasible"
def predict(warm,seq,m,prior):
    pi,T,B=m;x,y=pi
    for t,z in enumerate(warm):
        if t:x,y=x*T[0][0]+y*T[1][0],x*T[0][1]+y*T[1][1]
        x*=B[0][z];y*=B[1][z];s=x+y;assert s>0;x/=s;y/=s
    out=[]
    for z in seq:
        x,y=x*T[0][0]+y*T[1][0],x*T[0][1]+y*T[1][1]
        p=x*B[0][1]+y*B[1][1];a=p/prior;b=(1-p)/(1-prior);out.append(a/(a+b))
        x*=B[0][z];y*=B[1][z];s=x+y;assert s>0;x/=s;y/=s
    return np.array(out)
def fixture():
    # For exact synthetic stationary moments, reconstruct parameters and match c1/c2.
    n=0
    for mu in (.25,.5,.75):
        for v in (.01,.04):
            for lam in (-.75,-.25,.25,.75):
                c1=v*lam;c2=v*lam*lam;g=c2/c1;w=c1/g
                assert abs(g-lam)<1e-12 and abs(w-v)<1e-12 and 0<=mu-math.sqrt(w)<=mu+math.sqrt(w)<=1;n+=1
    return n
def run(roots):
    rows=read(roots);ts=np.array(sorted(rows));w=np.array([rows[t] for t in ts]);c=w[:,2];u=np.r_[0,(np.diff(c)>0).astype(int)]
    valid=np.array([t for t in range(10,len(ts)-1) if ts[t+1]-ts[t-10]==11*3600]);tt=ts[valid+1];y=u[valid+1];last=u[valid]
    stamp=lambda y,m:int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp())
    tr=np.flatnonzero(tt<stamp(2019,1));assert np.all(np.diff(tt[tr])==3600);seq=y[tr].tolist()
    prior=float(np.mean(seq));assert 0<prior<1
    f=np.stack([np.bincount(last[tr[y[tr]==cls]],minlength=2)+2.0 for cls in range(2)]);f/=f.sum(axis=1,keepdims=True)
    base=(f[1]/f.sum(axis=0))[last]
    names=["LAST","IID","MOM1","MOM2"];models=[gate(seq,mode) for mode in names[2:]]
    out=[]
    for j,(lo,hi,name) in enumerate([(stamp(2019,8),stamp(2019,10),"2019AugSep"),(stamp(2019,11),stamp(2020,1),"2019NovDec")]):
        sel=(tt>=lo)&(tt<hi);z=y[sel];t=tt[sel];k=len(t);assert np.all(np.diff(t)==3600)
        first=valid[sel][0];warm=u[first-9:first+1].tolist();pp=[base[sel],np.full(k,.5)]
        for m,status in models:
            if m is None:pp.append(base[sel]);continue
            p=predict(warm,z.tolist(),m,prior);change=z.copy();change[0]=1-change[0];q=predict(warm,change.tolist(),m,prior);assert p[0]==q[0]
            change=z.copy();change[-1]=1-change[-1];q=predict(warm,change.tolist(),m,prior);assert np.array_equal(p,q);pp.append(p)
        pp=np.array(pp);dd=pp>.5;pp=np.clip(pp,1e-12,1-1e-12)
        rng=np.random.default_rng(20261228+j);ix=((rng.integers(0,k,size=(1000,math.ceil(k/24)))[:,:,None]+np.arange(24))%k).reshape(1000,-1)[:,:k]
        def ba(a):return float((a[z==0].mean()+a[z==1].mean())/2)
        def cmp(a,b):
            diff=(a==z).astype(int)-(b==z).astype(int);yy=z[ix];v=diff[ix];nn0=(yy==0).sum(axis=1);nn1=(yy==1).sum(axis=1);ok=(nn0>0)&(nn1>0);bb=.5*((v*(yy==0)).sum(axis=1)[ok]/nn0[ok]+(v*(yy==1)).sum(axis=1)[ok]/nn1[ok])
            return dict(delta=ba(diff),raw_delta=float(diff.mean()),lower=float(np.sort(bb)[int(.05*len(bb))]),repairs=[int(((diff==1)&(z==c)).sum()) for c in (0,1)],harms=[int(((diff==-1)&(z==c)).sum()) for c in (0,1)],flips=int((a!=b).sum()))
        out.append(dict(name=name,n=k,classes=[int((z==a).sum()) for a in (0,1)],observed_covariance_signs=[int(np.sign(moment(z,k0))) for k0 in (1,2,3)],results=[dict(name=n,ba=ba(dd[i]==z),raw=float((dd[i]==z).mean()),balanced_nll=ba(-np.log(np.where(z,pp[i],1-pp[i]))),vsLAST=cmp(dd[i],dd[0])) for i,n in enumerate(names)]))
    return dict(fixtures=fixture(),hashes=HASHES,train=int(len(tr)),train_covariance_signs=[int(np.sign(moment(seq,k))) for k in (1,2,3)],gate_status=[status for _,status in models],windows=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
