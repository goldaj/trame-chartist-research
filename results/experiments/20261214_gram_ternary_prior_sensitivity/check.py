from itertools import product
from fractions import Fraction
from collections import Counter
L=range(3)
priors=(1,2,4) # pseudo-count represented in half-units
def parse(x,h):
 a=b=Fraction(1,3)
 H=[0]*3
 M=[[0]*3 for _ in L];H[x[0]]=1
 for t,j in enumerate(x[1:],1):
  p=x[t-1]
  a*=Fraction(2*M[p][j]+h,2*sum(M[p])+3*h)
  b*=Fraction(2*H[j]+h,2*t+3*h)
  H[j]+=1;M[p][j]+=1
  if a>=2*b:
   m=max(M[j]);return t+1,frozenset(i for i,v in enumerate(M[j]) if v==m)
 return 0,None
C=Counter()
for x in product(L,repeat=8):
 z=[parse(x,h) for h in priors]
 for h,(t,l) in zip(priors,z):
  C[f'front_{h}']+=bool(t)
 for k in (0,2):
  t0,v=z[1];t,w=z[k]
  C[f'same_front_{k}']+=bool(t and t==t0)
  C[f'candidate_only_{k}']+=bool(t and not t0)
  C[f'reference_only_{k}']+=bool(t0 and not t)
  C[f'both_different_time_{k}']+=bool(t0 and t and t0!=t)
  C[f'both_disjoint_letters_{k}']+=bool(t0 and t and not(v&w))
  if t and t==t0:assert v==w
print(dict(C))
