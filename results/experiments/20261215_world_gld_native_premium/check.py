from pathlib import Path
import sys,hashlib,json
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
p,model=map(Path,sys.argv[1:3])
pins=["201f1245f7e4b26e1eafe4e6862bf7dabca153db740a494001d6e10fe8436a83","a89cd5a1ee110c826cee8986f4a4cefa675e95ccc51c14b00f04405b288e0afa"]
assert [hashlib.sha256(i.read_bytes()).hexdigest() for i in [p,model]]==pins
s=p.read_text();ns={};before=sys.argv
try:
    sys.argv=[sys.argv[0],*sys.argv[3:]]
    exec(compile(s[:s.index('assert len(old)')],str(p),'exec'),ns)
finally:sys.argv=before
table=[(d,v[0],v[2],v[3]) for d,v in sorted(ns['V'].items()) if d>='2008-01-01' and min(v[0],v[2],v[3])>0]
date=np.asarray([u[0] for u in table],dtype='datetime64[D]').astype(int)
M=np.array([v[1:] for v in table])
def tok(a,M):
    i=np.searchsorted(date,a-2,side='right')-1
    if i<21 or a-date[i]>7 or np.any(np.diff(date[i-21:i+1])>5):return None
    U=np.log(M[i-21:i+1]);v=U[:,2]-U[:,1]
    def d(k):return [v[k],v[k]-v[k-1],np.sign(v[k]-v[k-20:k]).mean()]
    return np.r_[a-date[i],d(21),d(20)]
N=np.array(sorted(d for d in ns['old'] if d>='2008-01-01'),dtype='datetime64[D]')
ret=np.diff(np.log([ns['old'][str(d)] for d in N]))
gap=np.diff(N.astype(int))
i=np.arange(10,len(N)-1)
i=i[np.all(gap[i[:,None]-np.arange(10,-1,-1)]<=5,axis=1)]
R=[tok(int(N[j].astype(int)),M) for j in i];ok=np.array([r is not None for r in R]);i=i[ok];T=np.stack([r for r in R if r is not None])
for z in range(0,len(i),97):
    a=int(N[i[z]].astype(int));alt=M.copy();alt[date>a-2,1:]*=[3,5]
    np.testing.assert_equal(tok(a,alt),T[z])
R=ret[i[:,None]-np.arange(10,0,-1)];y=ret[i]>0;target=N[i+1];tr=target<np.datetime64('2019')
assert target[-1]<np.datetime64('2022')
s=model.read_text();a=s.index('def fit');b=s.index('def score');exec(compile(s[a:b],str(model),'exec'))
F=np.c_[R[:,-1],R[:,-3:].sum(1),R.sum(1),R.std(1)];C=np.c_[F,T[:,0]]
P={k:fit(v,tr) for k,v in dict(price=F,age=C,premium=np.c_[C,T[:,1:4]],delay=np.c_[C,T[:,4:]]).items()}
def ba(a,y):return float((a[y].mean()+a[~y].mean())/2)
stats={}
for tag,lo in [('2019_21','2019'),('2021','2021')]:
    m=target>=np.datetime64(lo);Y=y[m];B=(P['age'][m]>.5)==Y
    _,g=np.unique(target[m].astype('datetime64[M]'),return_inverse=True)
    N0=np.c_[np.bincount(g,weights=~Y),np.bincount(g,weights=Y)]
    J=np.random.default_rng(20261215).integers(len(N0),size=(1200,len(N0)));Q=N0[J].sum(1)
    out={}
    for k,v in P.items():
        w=v[m];h=(w>.5)==Y;d=h.astype(int)-B.astype(int)
        R0=np.c_[np.bincount(g,weights=d*~Y),np.bincount(g,weights=d*Y)]
        out[k]=dict(ba=ba(h,Y),brier=float(np.square(w-Y).mean()),repair=int(sum(h&~B)),harm=int(sum(~h&B)),
                    ci_vs_age=np.quantile(100*(R0[J].sum(1)/Q).mean(1),[.025,.975]).tolist())
    stats[tag]=dict(n=int(sum(m)),scores=out)
print(json.dumps(dict(train=int(sum(tr)),future_checks=len(range(0,len(i),97)),scores=stats),indent=2))
