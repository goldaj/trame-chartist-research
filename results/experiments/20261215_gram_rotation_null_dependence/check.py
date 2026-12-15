from itertools import product,combinations
from fractions import Fraction
from collections import Counter
import json

def pair(A,B):
    return sum(a<0<b for a,b in zip(A,B)),sum(a>0>b for a,b in zip(A,B))
w=list(product((-1,1),repeat=6));perms={n:[set(c) for c in combinations(range(6),n)] for n in range(7)}
Q=Counter()
for A,B in product(w,repeat=2):
    Q["n"]+=1;n=sum(b>0 for b in B);j=sum(a>0 for a in A)
    H=[pair(A,B[r:]+B[:r]) for r in range(6)]
    C=[pair(A,tuple(1 if i in S else -1 for i in range(6))) for S in perms[n]]
    mu=Fraction((6-j)*n,6);nu=Fraction(j*(6-n),6)
    for K in (H,C):
        assert Fraction(sum(x for x,y in K),len(K))==mu
        assert Fraction(sum(y for x,y in K),len(K))==nu
    assert H[3] in C
    # The change of one count in this binary fixture fixes the other exactly.
    assert all(x-y==n-j for x,y in C)
    h0,h3=H[0][0],H[3][0]
    Q["all_phases_identical"]+=len(set(H))==1
    Q["all_random_orders_identical"]+=len(set(C))==1
    Q["half_rotation_unchanged"]+=H[0]==H[3]
    Q["half_unchanged_but_other_phase_differs"]+=(H[0]==H[3] and len(set(H))>1)
    Q["all_phases_identical_but_permutation_differs"]+=(len(set(H))==1 and len(set(C))>1)
    Q["shift_vs_mean_opposite"]+=(h0-h3)*(h0-mu)<0
    Q["shift_vs_mean_only_one_null"]+=((h0==h3)!=(h0==mu))
    Q["rotation_vs_permutation_variance_differs"]+=Fraction(sum((x-mu)**2 for x,y in H),len(H))!=Fraction(sum((x-mu)**2 for x,y in C),len(C))
print(json.dumps(dict(Q),indent=2))
