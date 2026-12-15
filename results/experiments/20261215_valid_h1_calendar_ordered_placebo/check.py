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
year=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
K={'week':2*((o//H+3*24)%168)+s,'day':2*((o//H)%24)+s}
def weight(Y):return np.where(Y,.5/sum(Y),.5/sum(~Y))
def score(k,active,Y,b,base):
    f=np.bincount(k,weights=active*weight(Y)*np.where(b!=Y,1,-1),minlength=336)
    return base+float(np.maximum(f,0).sum())
def transitions(r):return int(sum(r!=np.roll(r,1)))
out={}
for yr in (2020,2021):
    m=year==yr;O,Y,S,AA=o[m],y[m],s[m],a[m]
    _,M=np.unique(O.astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    wt=weight(Y);base=float(wt@(S==Y));group=[np.flatnonzero(AA&(M==k)&(S==x)) for k in np.unique(M) for x in (False,True)]
    keys={n:v[m] for n,v in K.items()}
    R={name:{k:[] for k in keys} for name in ('rotate','shuffle')};c={k:[] for k in R}
    for way in R:
        rng=np.random.default_rng(20261215)
        for _ in range(128):
            z=Y.copy();count=0
            for g in group:
                if not len(g):continue
                x=z[g].copy()
                if way=='rotate':
                    z[g]=np.roll(x,rng.integers(len(x)))
                    assert transitions(z[g])==transitions(x)
                else:z[g]=rng.permutation(x)
                assert sum(z[g])==sum(x)
                count+=transitions(z[g])
            assert sum(z)==sum(Y) and sum(S&z)==sum(S&Y) and sum(AA&(S!=z))==sum(AA&(S!=Y))
            c[way].append(count)
            for k,kk in keys.items():R[way][k].append(score(kk,AA,z,S,base))
    out[yr]=dict(n=len(Y),baseline=base,actual_transitions=sum(transitions(Y[g]) for g in group),
        hindsight={k:score(kk,AA,Y,S,base) for k,kk in keys.items()},
        placebos={way:{k:dict(n_ge60=int(sum(np.array(R[way][k])>=.60)),q05_50_95=np.quantile(R[way][k],[.05,.5,.95]).tolist(),
                   transition_median=float(np.median(c[way]))) for k in keys} for way in R})
print(json.dumps(out,indent=2))

