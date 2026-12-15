from pathlib import Path
import hashlib,json,sys
import numpy as np
from research.token_grammar.wickchoir import read,bars
from research.token_grammar.triscope import fit
f=Path(sys.argv[1]);pin="b2dda10c974c4c82719d33b924f2c4e14866d1645efcdf0acd888b7d76786323"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
s=f.read_text();i=s.index('f=Path("exotic54')
V={}
exec(compile(s[:i],str(f),"exec"),V)
A=V["A"];H=3600;DAY=24*H;end=1640995200
source="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
ref="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
f=Path("daily39/private_predictions.npz")
assert hashlib.sha256(f.read_bytes()).hexdigest()==ref
t,y,p,q=[np.load(f)[j] for j in ("t","y","prior","additive")]
assert len(t)==1826 and max(t)<end
o=t-DAY
h,x=read("H1",Path("input"),H);k=h<end;h,x=h[k],x[k]
assert hashlib.sha256(h.astype("<i8").tobytes()+x.astype("<f8").tobytes()).hexdigest()==source
dt,dx=bars(h,x,DAY,H);D=dict(zip(dt,dx[:,3]))
np.testing.assert_equal(np.array([D[k]>D[j] for j,k in zip(o,t)]),y)
def features(day,A):
    K=day-H*np.arange(23,-1,-1)
    if not all(j in A for j in K) or day-DAY not in D:return None
    a=np.stack([A[k] for k in K])
    core=np.r_[np.log(D[day]/D[day-DAY]),a[:,1:4].mean(0)]
    def f(v):
        return np.r_[v.mean(0),v[12:].mean(0)-v[:12].mean(0)]
    c=a[:,4:6];d=a[:,6:8]
    shift=np.roll(c,12,axis=0) if day//DAY%2==0 else c
    return np.r_[core,f(c),f(d),f(shift)]
F=[features(j,A) for j in o];ok=np.array([v is not None for v in F])
X=np.array([v if v is not None else np.zeros(16) for v in F])
j=np.flatnonzero(ok)[0];assert o[j]+H in A
B=A.copy();B[o[j]+H]=A[o[j]+H]*7
np.testing.assert_equal(features(o[j],B),F[j])
cut=int(np.datetime64("2021","s").astype(int))
tr=ok&(t<cut-20*DAY);ev=ok&(o>=cut)
assert sum(tr)>=90 and ev.any()
P={"TWIN":q};masks={"common":X[:,:4],"first":X[:,:8],"extrema":np.c_[X[:,:4],X[:,8:12]],
   "half_swap":np.c_[X[:,:4],X[:,12:16]]}
for k,x in masks.items():
    v=q.copy();v[ev]=fit(x,q,y,tr,ev);P[k]=v
res={}
for k,lo,hi in [("S1","2021","2021-07-01"),("S2","2021-07-01","2022"),("full","2021","2022")]:
    m=(o>=int(np.datetime64(lo,"s").astype(int)))&(o<int(np.datetime64(hi,"s").astype(int)))
    yy=y[m];B=(q[m]>p[m])==yy
    _,g=np.unique(o[m].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)
    N=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
    rg=np.random.default_rng(20261215);J=rg.integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
    J=J[np.all(Q>0,axis=1)];Q=N[J].sum(1)
    D0={}
    for l,P0 in P.items():
        w=P0[m];h=(w>p[m])==yy;v=h.astype(int)-B.astype(int)
        R=np.c_[np.bincount(g,weights=v*yy),np.bincount(g,weights=v*~yy)]
        delta=100*(R[J].sum(1)/Q).mean(1)
        D0[l]=dict(ba=float((h[yy].mean()+h[~yy].mean())/2),brier=float(np.square(w-yy).mean()),
                  repair=int(sum(h&~B)),harm=int(sum(~h&B)),ci_pp=np.quantile(delta,[.025,.975]).tolist())
    res[k]=dict(n=int(sum(m)),eligible=int(sum(m&ok)),scores=D0)
print(json.dumps(dict(train=int(sum(tr)),minute_pins=V["PINS"],reference=ref,source=source,results=res),indent=2))
