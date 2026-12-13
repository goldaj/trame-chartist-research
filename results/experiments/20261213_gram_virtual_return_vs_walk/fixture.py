from itertools import product, pairwise
from collections import Counter
import json

C=((0,1),(1,2),(2,0))
def j(w):
    n=Counter(pairwise(w))
    currents=tuple(n[a,b]-n[b,a] for a,b in C)
    if w[0]==w[-1]:
        assert len(set(currents))==1
    return sum(currents)
def flags(w):
    return (j(w+(w[0],))!=0, w[-1]==w[0] and j(w)!=0,
            any(w[i]==w[-1] and j(w[i:])!=0 for i in range(len(w)-1)))
def first(w):
    out=[0,0,0]
    for i in range(2,len(w)+1):
        for k,b in enumerate(flags(w[:i])):
            if not out[k] and b: out[k]=i
    return tuple(out)
patterns=Counter()
boundaries=Counter()
examples={}
catalog={}
for w in product(range(3),repeat=8):
    a=first(w)
    v,r,l=a
    assert (not r or (v and v<=r and l and l<=r))
    assert a==first(tuple((x+1)%3 for x in w))
    for k in range(1,9):
        assert first(w[:k])==tuple(x if x<=k else 0 for x in a)
    patterns[''.join(str(int(x!=0)) for x in a)]+=1
    for i,k in enumerate(('V','R','L')):
        if a[i]: boundaries[k]+=1
    if v!=r: boundaries['V!=R']+=1
    if v!=l: boundaries['V!=L']+=1
    if l and not v: examples.setdefault('local_not_virtual',w)
    if v and not l: examples.setdefault('virtual_not_local',w)
    key=(tuple(sorted(w)),tuple(sorted(tuple(sorted(e)) for e in pairwise(w))))
    if key in catalog and catalog[key][1]!=a:
        examples.setdefault('same_unoriented_transitions',(catalog[key],(w,a)))
    catalog.setdefault(key,(w,a))
print(json.dumps({'acceptance_VRL':patterns,'boundaries':boundaries,'examples':examples},sort_keys=True,indent=2))
