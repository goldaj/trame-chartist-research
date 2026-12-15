import sys,json,hashlib
from pathlib import Path
import numpy as np
H=3600
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
d=np.load(f);t=d['t'];y=d['y'].astype(bool);p=d['prior'];B=d['cut'];o=t-H
assert len(o)==43800 and max(t)<1640995200 and np.all(o%H==0) and np.all(np.diff(o)>0)
v=np.column_stack([d[k] for k in ('min15','min5','only_h1')])
s=B>p;opp=(v>p[:,None])!=s[:,None];a=opp.any(1)
alt=v[np.arange(len(o)),np.argmax(opp,axis=1)]
assert np.all(((alt>p)!=s)[a])
year=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
tr=t<1577836800
keys={'hour_week':2*((o//H+3*24)%168)+s,'hour_day':2*((o//H)%24)+s}
def weight(Y):return np.where(Y,.5/sum(Y),.5/sum(~Y))
def sums(k,a,Y,b):
    return np.bincount(k,weights=a*weight(Y)*np.where(b!=Y,1,-1),minlength=336)
def train(z,keys):
    s0=s[tr];z=z[tr];a0=a[tr];k0=keys[tr]
    n=np.bincount(k0,weights=a0,minlength=336)
    return (n>=24)&(sums(k0,a0,z,s0)>0)
A={}
for n,k in keys.items():
    kept=train(y,k)
    np.testing.assert_equal(kept,train(np.where(tr,y,~y),k))
    A[n]=(kept,kept[k]&a)
out={'train':int(sum(tr)),'years':{}}
for yr in (2020,2021):
    m=year==yr;O,Y,S,AA=o[m],y[m],s[m],a[m]
    _,M=np.unique(O.astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    wt=weight(Y);base=float(wt@(S==Y));group=[np.flatnonzero(AA&(M==k)&(S==x)) for k in np.unique(M) for x in (False,True)]
    W=np.unique((O+3*24*H)//(7*24*H),return_inverse=True)[1]
    den=np.stack([np.bincount(W,weights=Y),np.bincount(W,weights=~Y)],axis=1)
    rng=np.random.default_rng(20261215)
    ix=rng.integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for n,K in keys.items():
        k=K[m];mx=float(np.maximum(sums(k,AA,Y,S),0).sum())
        null=[]
        prng=np.random.default_rng(20261215)
        for _ in range(128):
            z=Y.copy()
            for g in group:z[g]=prng.permutation(z[g])
            assert sum(z)==sum(Y) and sum(z&S)==sum(Y&S) and sum(~z&~S)==sum(~Y&~S)
            assert sum(AA&(S!=z))==sum(AA&(S!=Y))
            null.append(base+float(np.maximum(sums(k,AA,z,S),0).sum()))
        q=np.where(A[n][1][m],alt[m],B[m]);hit=(q>p[m])==Y
        dsig=hit.astype(int)-(S==Y)
        N=np.stack([np.bincount(W,weights=dsig*Y),np.bincount(W,weights=dsig*~Y)],axis=1)
        R[n]=dict(n_cells_train=int(sum(A[n][0])),ba=float(wt@hit),brier=float(np.square(q-Y).mean()),fix=int(sum(dsig==1)),harm=int(sum(dsig==-1)),
              hindsight=base+mx,null_q=np.quantile(null,[.05,.5,.95]).tolist(),
              ci_pp=(100*np.quantile((N[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out['years'][yr]=dict(n=len(Y),baseline=base,base_brier=float(np.square(B[m]-Y).mean()),results=R)
print(json.dumps(out,indent=2))
