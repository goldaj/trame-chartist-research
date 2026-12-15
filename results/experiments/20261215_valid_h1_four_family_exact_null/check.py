from pathlib import Path
from fractions import Fraction
from itertools import combinations
from collections import Counter
import hashlib,json,sys
import numpy as np
from scipy.stats import hypergeom
p=Path(sys.argv[1]);raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="b13ff792051ada1ccbf30a1214f38c6c010b3f9c68684ba5c1802249a093f570"
s=raw.decode();i=s.index("outcome={}")
orig=args=sys.argv[:];g={}
try:
    sys.argv=[orig[0],*orig[2:]];exec(compile(s[:i],str(p),"exec"),g)
finally:sys.argv=orig
y=g["y"];o=g["o"];B=g["B"];A=g["A"];score=g["base"]
good=B==y
def distribution(n,e,k):
    lo=max(0,k+e-n);hi=min(k,e)
    v=np.zeros(hi+1);v[lo:]=hypergeom.pmf(np.arange(lo,hi+1),n,e,k)
    np.testing.assert_allclose(sum(v),1,atol=1e-14)
    return v
d=distribution(6,3,3)
z=Counter(sum(j<3 for j in c) for c in combinations(range(6),3))
np.testing.assert_allclose(d,[z[j]/20 for j in range(4)],atol=1e-14)
U=A.any(1);masks=[(~good)&(~y),(~good)&y]
n=[int(sum(~y)),int(sum(y))]
b=[int(sum(good&~y)),int(sum(good&y))]
hit=[int(sum(U&t)) for t in masks]
assert sum(hit)==171
count=[np.array([1.]),np.array([1.])]
for week in np.unique(o//604800):
    for side in (False,True):
        h=(o//604800==week)&(B==side)
        N=int(sum(h))
        if not N:continue
        E=int(sum(h&~good));K=int(sum(h&U))
        j=int(not side)
        assert E==sum(h&masks[j])
        count[j]=np.convolve(count[j],distribution(N,E,K))
for d in count:np.testing.assert_allclose(sum(d),1,atol=1e-13)
weights=np.arange(len(count[0]))[:,None]*n[1]+np.arange(len(count[1]))[None,:]*n[0]
target=hit[0]*n[1]+hit[1]*n[0]
mass=count[0][:,None]*count[1][None,:]
tail=float(np.sum(mass[weights>=target]))
base=Fraction(b[0],2*n[0])+Fraction(b[1],2*n[1])
oracle=base+Fraction(hit[0],2*n[0])+Fraction(hit[1],2*n[1])
def ceil(x):return -(-x.numerator//x.denominator)
remaining=Fraction(3,5)-oracle
need=[ceil(2*j*remaining) for j in n]
cons=float(g["w"][good^(A.sum(1)>2)].sum())
print(json.dumps(dict(n=len(y),actual_hypergeom_p_ge=tail,tail_expected_among_512=512*tail,
    base=float(base),oracle=float(oracle),additional_best=min(need),additional_if_only_larger_class=max(need),
    min_total_repairs=sum(hit)+min(need),consensus_capture=(cons-score)/(float(oracle)-score)),indent=2))
