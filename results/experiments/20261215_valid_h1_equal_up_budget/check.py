import sys,json,hashlib,itertools
from pathlib import Path
import numpy as np
def cap(y,b,a,g):
    r=(b!=y)&a
    ones=np.bincount(g,weights=r&y);zero=np.bincount(g,weights=r&~y)
    return int(np.minimum(ones,zero).sum())
def ba(hit,y):return float((hit[y].mean()+hit[~y].mean())/2)
W=list(itertools.product((False,True),repeat=4))
checks=0
for y,b,a in itertools.product(W,repeat=3):
    y,b,a=map(np.array,(y,b,a))
    if min(sum(y),sum(~y))==0: continue
    for g in (np.zeros(4,dtype=int),np.array([0,0,1,1])):
        x=np.array(W)&a
        hit=(x^b)==y
        legal=np.ones(len(x),dtype=bool)
        for k in np.unique(g):
            sel=g==k
            legal &= np.sum((x^b)[:,sel],1)==sum(b[sel])
        exact=ba(b==y,y)+cap(y,b,a,g)*(.5/sum(y)+.5/sum(~y))
        assert abs(np.max((hit[:,y].mean(1)+hit[:,~y].mean(1))[legal]/2)-exact)<1e-12
        checks+=1
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
d=np.load(f);t=d['t'];y=d['y'].astype(bool);p=d['prior'];b=d['cut']>p
assert len(t)==43800 and np.all(t%3600==0) and max(t)<1640995200 and np.all(np.diff(t)>0)
o=(t-3600).astype('datetime64[s]')
a=np.any(np.array([d[k]>p for k in ('min15','min5','only_h1')])!=b,axis=0)
out={'fixture_checks':checks,'years':{}}
for yr in (2020,2021):
    m=o.astype('datetime64[Y]').astype(int)+1970==yr
    O,Y,B,A=o[m],y[m],b[m],a[m]
    _,M=np.unique(O.astype('datetime64[M]'),return_inverse=True)
    _,D=np.unique(O.astype('datetime64[D]'),return_inverse=True)
    G={'year':np.zeros(len(O),dtype=int),'month':M,'day':D}
    unit=.5/sum(Y)+.5/sum(~Y)
    base=ba(B==Y,Y)
    r=(B!=Y)&A
    pairs={k:cap(Y,B,A,g) for k,g in G.items()}
    perms={k:[] for k in G}
    groups=[np.flatnonzero((M==k)&(B==v)) for k in np.unique(M) for v in (False,True)]
    rng=np.random.default_rng(20261215)
    for _ in range(128):
        z=Y.copy()
        for i in groups:z[i]=rng.permutation(z[i])
        assert ba(B==z,z)==base
        for k,g in G.items():perms[k].append(base+unit*cap(z,B,A,g))
    out['years'][yr]=dict(n=len(O),disagree=int(sum(A)),baseline=base,free=ba((B==Y)|A,Y),
         repairs_down=int(sum(r&~Y)),repairs_up=int(sum(r&Y)),pair_unit=unit,minimum_pairs_to_60=int(np.ceil(max(0,(.60-base)/unit))),
         caps={k:dict(pairs=v,ba=base+unit*v,null_quantiles=np.quantile(perms[k],[.05,.5,.95]).tolist()) for k,v in pairs.items()})
print(json.dumps(out,indent=2))
