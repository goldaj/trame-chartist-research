from itertools import product
from functools import lru_cache
from collections import Counter
import json
sign=lambda x:(x>0)-(x<0)
W=((20,21,22),(1,21,22),(1,2,22))
@lru_cache(None)
def cert(c):
    a,b,d=c;q=(a+b+d,b+d,d)
    outcomes={sign(sum(i*j for i,j in zip(c,w))) for w in W}
    if not any(q):s=0;assert outcomes=={0}
    elif min(q)>=0:s=1;assert outcomes=={1}
    elif max(q)<=0:s=-1;assert outcomes=={-1}
    else:s=None;assert {1,-1}<=outcomes
    return s
def encode(word):
    c=[0,0,0];k=0;l=0;first=None
    for i,x in enumerate(word,1):
        if x:c[abs(x)-1]+=sign(x);k+=x>0;l+=x<0
        if not first and k and l and k+l>=3:
            d=cert(tuple(c))
            if d:first=(i,d,sign(k-l),sign(sum(word[:i])))
    d=cert(tuple(c))
    return (d,first,sign(k-l),sign(sum(word)),bool(k and l and k+l>=3))
R=Counter();examples={}
for w in product(range(-3,4),repeat=6):
    d,f,m,lin,qual=encode(w)
    D,F,_,_,Q=encode(tuple(-x for x in w))
    assert Q==qual and D==(None if d is None else -d)
    assert F==(None if f is None else (f[0],-f[1],-f[2],-f[3]))
    R['total']+=1
    if qual:
        R['qualified']+=1;R['cert_final']+=bool(d)
        R['exact_tie']+=d==0;R['ambiguous']+=d is None
        if d:
            assert d==lin;R['cert_majority_tie']+=m==0
        if d is None:
            R['ambiguous_majority_nontie']+=m!=0;R['ambiguous_linear_nontie']+=lin!=0
            if 'calibration_collision' not in examples:
                examples['calibration_collision']=[w,[sum(sign(x)*v[abs(x)-1] for x in w if x) for v in W]]
    if f:
        i,s,m0,lin0=f;assert lin0==s
        assert encode(w[:i])[1]==f and encode(w[:i]+(3,)*(6-i))[1]==f
        R['emitted']+=1;R[f'emitted_at_{i}']+=1
        R['majority_tie_at_emit']+=m0==0
        R['opposite_final_cert']+=d==-s
        R['final_ambiguous']+=d is None
        if d==-s and 'early_reversed' not in examples:examples['early_reversed']=[w,f,d]
print(json.dumps(dict(metrics=R,examples=examples),indent=2))
