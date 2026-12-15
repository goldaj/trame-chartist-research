from itertools import product
from collections import Counter
import json

def first(path,k):
    for i,x in enumerate(path[1:],2):
        if abs(x-path[0])>=k:return (i,1 if x>path[0] else -1)
    return (0,0)

def automaton(X,k,s):
    active={(x,x) for x in X[0]}; found=set(); checks=0
    feasible=set(X[0])
    for i,J in enumerate(X[1:],2):
        nxt=set()
        for o,p in active:
            for x in J:
                checks+=1
                if s is not None and abs(x-p)>s:continue
                if abs(x-o)>=k:found.add((i,1 if x>o else -1))
                else:nxt.add((o,x))
        active=nxt
        feasible={x for x in J if s is None or any(abs(x-p)<=s for p in feasible)}
    # Continually preserve trajectory feasibility after absorption as well.
    if active:found.add((0,0))
    return found,checks,feasible

def outcomes(X,k,s):
    # For completed prefixes, an early crossing may be ruled out by later observations.
    # Run a backward feasibility mask, then emit first crossings on viable paths.
    mask=[set(x) for x in X]
    if s is not None:
        for i in range(len(X)-2,-1,-1):
            mask[i]={x for x in mask[i] if any(abs(x-y)<=s for y in mask[i+1])}
    return automaton(mask,k,s)[:2]

C=Counter();examples={}
for word in product((-1,0,1),repeat=6):
    for gap in (False,True):
        X=[tuple(range(x-1,x+2)) for x in word]
        if gap:X[2]=tuple(range(-2,3))
        for n in range(1,7):
            Z=X[:n]
            paths=list(product(*Z))
            for s in (0,1,2):
                allowed=[p for p in paths if all(abs(a-b)<=s for a,b in zip(p,p[1:]))]
                for k in (2,3):
                    exact,c=outcomes(Z,k,s)
                    expected={first(x,k) for x in allowed}
                    assert exact==expected and bool(exact)==bool(allowed)
                    C['queries']+=1; C['state_checks']+=c;C['full_paths']+=len(paths)
                    if n!=6:continue
                    relaxed,_=outcomes(Z,k,None)
                    assert exact<=relaxed
                    prefix_online,_,_=automaton(Z,k,s)
                    assert exact<=prefix_online
                    key=f'{s}_{k}_{int(gap)}'
                    C[key+'_relax_extra']+=relaxed!=exact
                    C[key+'_sticky_extra']+=prefix_online!=exact
                    if relaxed!=exact:
                        examples.setdefault(key,dict(word=word,exact=sorted(exact),relaxed=sorted(relaxed)))
print(json.dumps(dict(words=3**6,counts=C,examples=examples),indent=2))
