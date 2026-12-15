from itertools import product
from functools import lru_cache
from collections import Counter
import json
sign=lambda x:(x>0)-(x<0)
@lru_cache(None)
def compare(p,n):
    bal=[i-j for i,j in zip(p,n)]
    upper=[sum(bal[k+1:]) for k in range(3)]
    tails=[u+b for u,b in zip(upper,bal)]
    low=[u-j for u,j in zip(upper,n)]
    high=[u+i for u,i in zip(upper,p)]
    common=0 if not any(tails) else 1 if min(tails)>=0 else -1 if max(tails)<=0 else None
    diff=0 if not sum(p+n) else 1 if min(low)>=0 else -1 if max(high)<=0 else None
    if diff:
        assert common==diff
    score=sum((k+1)*v for k,v in enumerate(bal))
    L=[score+20*z for z in low]
    H=[score+20*z for z in high]
    # A threshold on a boundary rank puts just its negatives (or positives) high.
    # Since lower ranks are all below the boundary, and upper ranks are all above it,
    # these are admissible explicit calibrations with strict separation of ranks.
    if diff is None: assert min(L)<0<max(H)
    elif diff: assert all(sign(x)==diff for x in L+H)
    return common,diff,(min(L),max(H))
def parse(word):
    p=[0]*3;n=[0]*3;first=[None,None];state=(0,0,(0,0));valid=False
    for i,x in enumerate(word,1):
        if x:(p if x>0 else n)[abs(x)-1]+=1
        valid=bool(sum(p) and sum(n) and sum(p+n)>=3)
        if valid:
            state=compare(tuple(p),tuple(n))
            for k,s in enumerate(state[:2]):
                if first[k] is None and s:first[k]=(i,s)
    return state,first,valid
C=Counter();examples={}
for w in product(range(-3,4),repeat=6):
    (c,v,ext),(a,b),valid=parse(w)
    (c2,v2,_),(a2,b2),other=parse(tuple(-x for x in w))
    assert valid==other and c2==(None if c is None else -c) and v2==(None if v is None else -v)
    assert b2==((b[0],-b[1]) if b else None)
    if not valid:continue
    C['qualified']+=1
    C['common_final']+=bool(c);C['individual_final']+=bool(v)
    C['both_signs_final']+=v is None
    C['common_tie_lost']+=c==0 and v is None
    C['cert_common_but_mixed']+=bool(c and v is None)
    C['common_emit']+=bool(a);C['individual_emit']+=bool(b)
    if b:
        assert a and a[0]<=b[0]
        assert parse(w[:b[0]]+(3,)*(6-b[0]))[1][1]==b
        C['both_emit_later']+=a[0]<b[0]
        C['both_emit_sign_diff']+=a[1]!=b[1]
    if c and v is None and 'common_fails' not in examples:
        examples['common_fails']=[w,c,ext]
print(json.dumps(dict(metrics=C,examples=examples),indent=2))
