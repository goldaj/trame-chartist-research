from itertools import product
from collections import Counter
import json
def first(x,swap):
    s=lo=0
    for i,k in enumerate(x,1):
        s+=swap*k;lo=min(lo,s)
        if s-lo>=2:return i
    return len(x)+1
C=Counter();E={}
for y in product((-1,0,1),repeat=6):
    for i in range(7):
        X=[y[:i]+(a,)+y[i:] for a in (-1,0,1)]
        for name,swap in [('rise',1),('fall',-1)]:
            p=[first(x,swap) for x in X]
            assert p[2]<=p[1]<=p[0] if swap==1 else p[0]<=p[1]<=p[2]
            for j in range(1,8):
                assert [min(z,j+1) for z in p]==[first(x[:j],swap) for x in X]
            C[name+'_cases']+=1
            C[name+'_exact']+=len(set(p))==1
            C[name+'_uncertain_presence']+=min(p)<8 and max(p)==8
            C[name+'_three_dates']+=len(set(p))==3
            C[name+'_ambiguous_present_zero_fill']+=p[1]<8 and len(set(p))>1
            C[name+'_ambiguous_absent_zero_fill']+=p[1]==8 and len(set(p))>1
            if len(set(p))==3:E.setdefault(name,(y,i,p))
assert first([0,1,1],1)==3 and first([-1,1,1],1)==3 and first([1,1,1],1)==2
print(json.dumps(dict(unique_masks=7*3**6,counts=dict(C),examples=E),indent=2))
