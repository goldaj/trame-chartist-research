from itertools import product
from collections import Counter
import json
def sgn(x):return (x>0)-(x<0)
def first(x,k):
    lo=x[0]
    for i,z in enumerate(x):
        lo=min(lo,z)
        if z-lo>=k:return i+1
    return len(x)+1
C=Counter();E={}
Z=list(product((-1,0,1),repeat=6))
for q in product((0,1,2),repeat=6):
    Q=[3*a for a in q]
    cl=[tuple(a+b for a,b in zip(Q,z)) for z in Z]
    D={sgn(x[-1]-x[0]) for x in cl}
    assert D=={sgn(k) for k in range(Q[-1]-Q[0]-2,Q[-1]-Q[0]+3)}
    C['unique_direction']+=len(D)==1
    for k in (2,4):
        F={first(x,k) for x in cl};nominal=first(Q,k)
        assert nominal in F
        C[f'unique_date_{k}']+=len(F)==1
        C[f'ambiguous_presence_{k}']+=7 in F and len(F)>1
        C[f'unique_direction_ambiguous_date_{k}']+=len(D)==1 and len(F)>1
        if len(D)==1 and len(F)>1:E.setdefault(str(k),[q,sorted(D),sorted(F)])
print(json.dumps(dict(words=3**6,completions_each=3**6,counts=dict(C),examples=E),indent=2))
