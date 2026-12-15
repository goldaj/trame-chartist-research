from bisect import bisect_left
from itertools import product,accumulate,combinations
from collections import defaultdict, Counter
import json
A=(-2,-1,1,2)
def step(s,x):
    i=bisect_left(s,x)
    if i==len(s):s.append(x)
    else:s[i]=x
def state(z):
    p=[];m=[]
    for x in z:step(p,x);step(m,-x)
    return p,m
def end(z):
    a,b=state(z)
    return len(a),len(b)
def brute(z):
    return tuple(max(k for k in range(1,len(z)+1) if any(all(d*(b-a)>0 for a,b in zip(s,s[1:])) for s in combinations(z,k))) for d in (1,-1))
for w in product(A,repeat=4):
    z=(0,*accumulate(w))
    assert end(z)==brute(z)
G=[defaultdict(Counter) for _ in range(3)]
P=list(product(A,repeat=2))
for w in product(A,repeat=6):
    z=(0,*accumulate(w));x=z[-1];p,m=state(z)
    basic=(x,len(p),len(m))
    hist=basic+tuple(w.count(s) for s in A)
    tails=tuple(y-x for y in p),tuple(y+x for y in m)
    seq=[]
    for u,v in P:
        p0,m0=(list(y) for y in tails)
        for t in (u,u+v):step(p0,t);step(m0,-t)
        pair=len(p0),len(m0)
        assert pair==end((*z,x+u,x+u+v))
        seq.append(pair)
    for mode,s in zip(G,(basic,hist,tails)):
        mode[s][tuple(seq)]+=1
res={}
for name,g in zip(('lengths','plus_histogram','exact_centered_tails'),G):
    bad={s:v for s,v in g.items() if len(v)>1}
    res[name]={'states':len(g),'ambiguous_states':len(bad),'prefixes_in_ambiguous_states':sum(sum(v.values()) for v in bad.values()),'best_deterministic_exact_suffix_vectors':sum(max(v.values()) for v in g.values())}
assert not res['exact_centered_tails']['ambiguous_states']
print(json.dumps(dict(prefixes=len(A)**6,suffixes=len(P),results=res),indent=2))
