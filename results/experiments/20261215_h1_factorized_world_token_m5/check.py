import sys,hashlib,json
from pathlib import Path
from collections import Counter
import numpy as np
import pandas as pd
from scipy.special import expit,logit
H=3600;END=1640995200;MID=1577836800
root,pred=map(Path,sys.argv[1:3])
PINS={2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c',
2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',
2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
b={}
for y,h in PINS.items():
    f=root/f'BTCUSD_bitstamp_1min_{y}.csv.gz';assert hashlib.sha256(f.read_bytes()).hexdigest()==h
    x=pd.read_csv(f,usecols=['datetime_utc','open','close'])
    t=pd.to_datetime(x.datetime_utc,utc=True).to_numpy(dtype='datetime64[s]').astype('int64')
    assert np.all(t%60==0) and np.all(np.diff(t)>0) and max(t)<END
    O=x.open.to_numpy();C=x.close.to_numpy()
    cuts=np.r_[0,np.flatnonzero(np.diff(t//300))+1,len(t)]
    for l,r in zip(cuts,cuts[1:]):
        if r-l==5 and t[l]%300==0 and t[r-1]-t[l]==240:b[int(t[l])+300]=1 if C[r-1]>O[l] else -1
def morph(w,early=False):
    age=last=sg=0
    for v in w:
        if age and v!=sg:last=sg;age=0
        sg=v;age+=1
        if age==4:last=sg;age=0
    return (sum(w[-6:-4] if early else w[-2:]),sum(w[-6:]),last,age)
def token(t,b):
    keys=list(range(t-H-13*300,t-H+1,300))
    assert len(keys)==14 and max(keys)==t-H
    if not all(j in b for j in keys):return None
    w=[b[j] for j in keys]
    return morph(w),morph(w,early=True)
z={k*300:(-1)**k for k in range(1,15)};t0=14*300+H
assert token(t0,z)==token(t0,{**z,t0:99})
assert token(t0,{k:v for k,v in z.items() if k!=14*300}) is None
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
j=np.load(pred);t=j['t'];o=t-H;y=j['y'].astype(bool);p=j['prior'];base=j['cut']
assert len(t)==43800 and max(t)<END and np.all(o%H==0) and np.all(np.diff(o)>0)
F=[token(k,b) if k>=1546300800 else None for k in o]
ok=np.array([v is not None for v in F]);tr=ok&(t<MID)
V=[None if f is None else f[0] for f in F];L=[None if f is None else f[1] for f in F]
freq=float(y[tr].mean());assert sum(tr)>8000
def tables(X,Y):
    pair=Counter();tp=Counter();joint=Counter();tj=Counter()
    for i in np.flatnonzero(tr):
        k=X[i];pair[k[:2]]+=1;tp[k[:2]]+=int(Y[i]);joint[k]+=1;tj[k]+=int(Y[i])
    return pair,tp,joint,tj
p0,p1,j0,j1=tables(V,y);q0,q1,k0,k1=tables(L,y)
assert tables(V,np.where(tr,y,~y))==(p0,p1,j0,j1)
def decode(k,ta,mode):
    pair,tp,joint,tj=ta
    pri=(tp[k[:2]]+16*freq)/(pair[k[:2]]+16)
    if mode=='pair':return pri
    return (tj[k]+16*(pri if mode=='backoff' else freq))/(joint[k]+16)
arms={'CUT':base}
for k,T,mode in [('pair',V,'pair'),('joint',V,'joint'),('backoff',V,'backoff'),('shifted',L,'backoff')]:
    ta=(q0,q1,k0,k1) if T is L else (p0,p1,j0,j1)
    vv=np.array([decode(T[i],ta,mode) for i in np.flatnonzero(ok)])
    w=base.copy();w[ok]=expit(logit(w[ok])+.25*(logit(vv)-logit(freq)));arms[k]=w
out=dict(n_train=int(sum(tr)),training_states_pair=len(p0),training_states_aligned=len(j0),training_states_shifted=len(k0),pins=PINS,years={})
for yr in (2020,2021):
    m=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    Y=y[m];th=p[m];hit0=(base[m]>th)==Y
    _,g=np.unique((o[m]+3*24*H)//(7*24*H),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for k,W in arms.items():
        w=W[m];hit=(w>th)==Y;diff=hit.astype(int)-hit0.astype(int)
        num=np.stack([np.bincount(g,weights=diff*Y),np.bincount(g,weights=diff*~Y)],axis=1)
        R[k]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.square(w-Y).mean()),fix=int(sum(diff==1)),harm=int(sum(diff==-1)),
                  ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out['years'][yr]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),unseen=int(sum(V[i] not in j0 for i in np.flatnonzero(m&ok))),
          shifted_unseen=int(sum(L[i] not in k0 for i in np.flatnonzero(m&ok))),scores=R)
print(json.dumps(out,indent=2))
