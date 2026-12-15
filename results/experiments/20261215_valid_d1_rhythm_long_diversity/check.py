from pathlib import Path
import contextlib,hashlib,io,json,sys,runpy
from fractions import Fraction
import numpy as np
from scipy.stats import hypergeom
p=Path(sys.argv[1]);pin="8c64c62c1ae0ecdd073270e0581f902cfd03d68203c9c687cf7862244d054855"
assert hashlib.sha256(p.read_bytes()).hexdigest()==pin
old=sys.argv
try:
    sys.argv=[str(p),*old[2:]]
    with contextlib.redirect_stdout(io.StringIO()):s=runpy.run_path(str(p))
finally:sys.argv=old
Y=s['Y'];B=s['B'];T=s['T'];H=s['H'];d=s['t'][s['te']];base=s['q'][s['te']]>s['p'][s['te']]
assert len(Y)==365
v=np.array([H[k,'anchored']!=B for k in ('old','recent','long')]).T
ok=v&~B[:,None];old2=ok[:,:2].any(1);union=ok.any(1)
N=[int((~Y).sum()),int(Y.sum())];w=np.where(Y,.5/N[1],.5/N[0]);left=~B&~old2
new=left&v[:,2];p_counts=[int(sum(new&~Y)),int(sum(new&Y))]
def cap(k):
    u=B|k
    return Fraction(int(sum(u&~Y)),2*N[0])+Fraction(int(sum(u&Y)),2*N[1])
null=[np.array([1.]),np.array([1.])]
mo=d.astype('datetime64[s]').astype('datetime64[M]')
for j in np.unique(mo):
    for side in (False,True):
        m=(mo==j)&(base==side);n=int(sum(m));e=int(sum(m&left));k=int(sum(m&v[:,2]))
        if n==0:continue
        lo=max(0,e+k-n);hi=min(e,k);a=np.zeros(hi+1);a[lo:]=hypergeom.pmf(np.arange(lo,hi+1),n,e,k)
        i=int(not side);null[i]=np.convolve(null[i],a)
R=np.arange(len(null[0]))[:,None]*N[1]+np.arange(len(null[1]))[None,:]*N[0]
pvalue=float(np.clip((null[0][:,None]*null[1][None,:])[R>=p_counts[0]*N[1]+p_counts[1]*N[0]].sum(),0,1))
need=(Fraction(3,5)-cap(union))*2*min(N)
weights=sorted([Fraction(1,2*N[int(j)]) for j in Y[union]],reverse=True)
cum=cap(np.zeros(B.shape,dtype=bool));min60=None
for i,x in enumerate(weights,1):
    cum+=x
    if cum>=Fraction(3,5):
        min60=i;break
a=v.sum(1)
print(json.dumps(dict(n=len(Y),baseline=float(w@B),switches=v.sum(0).tolist(),repairs=ok.sum(0).tolist(),
    repair_intersection=(ok.T.astype(int)@ok.astype(int)).tolist(),new_long=int(sum(new)),conditional_null=pvalue,
    union_total=int(sum(union)),oracle_2=float(cap(old2)),oracle_3=float(cap(union)),
    min_perfect_repairs_if_60=min60,remaining_best_case=-(-need.numerator//need.denominator) if need>0 else 0,
    any=float(w@(B^(a>=1))),two_or_more=float(w@(B^(a>=2)))),indent=2))
