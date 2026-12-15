from itertools import product,accumulate
from collections import Counter,defaultdict
import json
alphabet=list(product(range(-1,2),repeat=2))
def cert(a,b):
    # Intermediate displacement from the starting spread in each ordering.
    p,q=a,-b
    return a-b==0 and p!=0 and q!=0, p if p==q and a-b==0 else 0
def emit(seq,kind='cert'):
    n=0
    for i,(a,b) in enumerate(seq,1):
        good,d=cert(a,b)
        assert not d
        if kind=='flow':good=a==b and a!=0
        if kind=='snap':good=False  # no movement away from starting spread and back visible
        if good:n+=1
        elif kind!='unlinked':n=0
        if n==2:return i
    return None

counts=Counter();alias=defaultdict(set)
witness={}
for w in product(alphabet,repeat=5):
    u=emit(w)
    w2=emit(w,'unlinked')
    assert u==emit(w,'flow') and emit(w,'snap') is None
    assert u==emit(tuple((b,a) for a,b in w))
    assert u==emit(tuple((-a,-b) for a,b in w))
    assert w2 is not None and w2<=u if u is not None else True
    counts['total']+=1
    counts['emit']+=u is not None
    counts['unlinked']+=w2 is not None
    if u:
        counts[f'at_{u}']+=1
        counts['precedence_A_first_plus']+=w[u-1][0]>0
        counts['precedence_B_first_plus']+=-w[u-1][1]>0
        for xyz in alphabet:assert emit(w[:u]+(xyz,)*(5-u))==u
    sig=tuple(accumulate(a-b for a,b in w))
    alias[sig].add(u)
    if sig==(0,)*5 and str(u) not in witness:witness[str(u)]=w
counts['spread_classes']=len(alias)
counts['spread_classes_aliased']=sum(len(s)>1 for s in alias.values())
print(json.dumps(dict(metrics=counts,witness_zero_spread=witness),indent=2))
