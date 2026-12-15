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
vm=np.abs(v-p[:,None]);bm=np.abs(B-p)
j=np.argmax(np.where(opp,vm,-1),axis=1)
dm=vm[np.arange(len(o)),j];alt=v[np.arange(len(o)),j]
assert np.all(((alt>p)!=s)[a])
rob=np.minimum(bm,dm)
assert np.all(np.sign(.011+np.array([.01,-.01]))==1)
assert np.all(np.sign(-.011+np.array([.01,-.01]))==-1)
assert np.sign(.004-.01)==-1
year=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
tr=(t<1577836800)&a
qv=(.25,.5,.75,.9)
def schedule(ignored_label):return np.quantile(rob[tr],qv)
eps=schedule(y)
np.testing.assert_equal(eps,schedule(~y))
for e in eps:
    stable=a&(rob>e)
    for sign in (-1,1):
        assert np.all(((B[stable]+sign*e)>p[stable])==s[stable])
        assert np.all(((alt[stable]+sign*e)>p[stable])!=s[stable])
out={'train_disagreements':int(sum(tr)),'eps':eps.tolist(),'years':{}}
for yr in (2020,2021):
    m=year==yr;O,Y,S,A=o[m],y[m],s[m],a[m]
    _,M=np.unique(O.astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    wt=np.where(Y,.5/sum(Y),.5/sum(~Y));base=float(wt@(S==Y));group=[np.flatnonzero(A&(M==k)&(S==x)) for k in np.unique(M) for x in (False,True)]
    W=np.unique((O+3*24*H)//(7*24*H),return_inverse=True)[1]
    den=np.stack([np.bincount(W,weights=Y),np.bincount(W,weights=~Y)],axis=1)
    rng=np.random.default_rng(20261215)
    ix=rng.integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    wrepair=wt*(S!=Y)
    for k,e in zip(qv,eps):
        ok=A&(rob[m]>e)
        null=[]
        prng=np.random.default_rng(20261215)
        for _ in range(128):
            nz=np.zeros(len(Y),bool)
            for g in group:
                n=int(sum(ok[g]))
                if n:nz[prng.choice(g,n,replace=False)]=True
            assert sum(nz)==sum(ok)
            null.append(base+float(wrepair@nz))
        q=np.where(ok&(dm[m]>bm[m]),alt[m],B[m]);hit=(q>p[m])==Y
        dsig=hit.astype(int)-(S==Y)
        N=np.stack([np.bincount(W,weights=dsig*Y),np.bincount(W,weights=dsig*~Y)],axis=1)
        R[str(k)]=dict(qualified=int(sum(ok)),oracle=base+float(wrepair@ok),matched_null=np.quantile(null,[.05,.5,.95]).tolist(),
              ba=float(wt@hit),brier=float(np.square(q-Y).mean()),fix=int(sum(dsig==1)),harm=int(sum(dsig==-1)),
              ci_pp=(100*np.quantile((N[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out['years'][yr]=dict(n=len(Y),baseline=base,base_brier=float(np.square(B[m]-Y).mean()),disagreements=int(sum(A)),results=R)
print(json.dumps(out,indent=2))
