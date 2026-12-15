from pathlib import Path
from fractions import Fraction
import hashlib,json,sys,contextlib,io,runpy
import numpy as np
from scipy.stats import hypergeom
prev,g=map(Path,sys.argv[1:3])
pins=["36a4081c23e33fac53d8a42336842f280d35804b852d6d2c865489e1cde58295","8c9848648313fab329f8424d6c7db57c8968d5d8753a2e2b95a65d2c59fa7a51"]
assert [hashlib.sha256(v.read_bytes()).hexdigest() for v in (prev,g)]==pins
orig=sys.argv[:]
try:
    sys.argv=[str(prev),*orig[6:]]
    with contextlib.redirect_stdout(io.StringIO()):A=runpy.run_path(str(prev))
    sys.argv=[str(g),*orig[3:6]]
    with contextlib.redirect_stdout(io.StringIO()):G=runpy.run_path(str(g))
finally:sys.argv=orig
for k in ('t','y','p','q'):np.testing.assert_equal(A[k],G[k])
t,y,p,q=[G[k] for k in ('t','y','p','q')]
B=q>p;K=B==y
count=[int(sum(~y)),int(sum(y))]
w=np.where(y,.5/count[1],.5/count[0])
U=A['E']|A['S'].any(1);m=t.astype('datetime64[s]').astype('datetime64[M]')
assert np.isclose(w@(K|U),A['O']['oracle_full_available'])
def exact(a,b):
    H=[np.array([1.]),np.array([1.])]
    obs=sum(b&~y)*count[1]+sum(b&y)*count[0]
    for month in np.unique(m):
        for side in (False,True):
            pin=(m==month)&(B==side);n=int(sum(pin))
            if not n:continue
            e=int(sum(pin&left));k=int(sum(pin&a));k0=max(0,e+k-n);k1=min(e,k)
            X=np.zeros(k1+1);X[k0:]=hypergeom.pmf(np.arange(k0,k1+1),n,e,k)
            idx=int(not side);H[idx]=np.convolve(H[idx],X)
    W=np.arange(len(H[0]))[:,None]*count[1]+np.arange(len(H[1]))[None,:]*count[0]
    return float(np.clip(np.sum((H[0][:,None]*H[1][None,:])[W>=obs]),0,1))
def min60(mask):
    weights=sorted([Fraction(1,2*count[int(j)]) for j in y[mask&~K]],reverse=True)
    total=Fraction(int(sum(K&~y)),2*count[0])+Fraction(int(sum(K&y)),2*count[1])
    for n,v in enumerate(weights,1):
        total+=v
        if total>=Fraction(3,5):return n
    return None
C={k:(v>p)!=B for k,v in G['P'].items() if k!='TWIN'}
for k,s in C.items():assert np.isclose(w@(K^s),G['scores'][k]['ba'])
R={}
for label,f in [('published_menu',U),('plus_close_age',U|C['close_age'])]:
    left=~K&~f
    R[label]=dict(initial_oracle=float(w@(K|f)),reference_min_for_60=min60(f),arms={})
    for k,s in C.items():
        new=s&left
        R[label]['arms'][k]=dict(novel=int(sum(new)),shared=int(sum(s&~K&f)),harm=int(sum(s&K)),
          added_pp=float(100*(w@new)),new_oracle=float(w@(K|f|s)),best_case_corrections_to_60=min60(f|s),exact_null=exact(s,new))
print(json.dumps(dict(n=len(y),base=float(w@K),pins=pins,results=R),indent=2))
