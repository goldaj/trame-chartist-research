import itertools as I, collections as C, json
from functools import lru_cache

@lru_cache(None)
def survive(a, g):
    if abs(a)>=3:
        raise ValueError("outside entry")
    if len(g)>12:
        raise ValueError("unqualified group size")
    # Reachable subset masks only. The prefix balance is determined by the mask.
    end=(1<<len(g))-1
    v={0:a}
    for mask in range(end):
        if mask not in v:
            continue
        for j,x in enumerate(g):
            b=1<<j
            if mask&b: continue
            s=v[mask]+x
            if abs(s)<3:
                v[mask|b]=s
    return end in v

def oracle(a,g):
    for seq in set(I.permutations(g)):
        s=a
        for x in seq:
            s+=x
            if abs(s)>=3: break
        else: return True
    return False

def deadline(gs):
    a=0
    for i,g in enumerate(gs,1):
        if not survive(a,g): return i
        a+=sum(g)
    return 0

def oracle_deadline(a,b):
    mx=0
    for sa,sb in I.product(set(I.permutations(a)),set(I.permutations(b))):
        s=0; step=0
        for i,g in enumerate((sa,sb),1):
            for x in g:
                s+=x
                if abs(s)>=3: step=i; break
            if step: break
        if not step: return 0
        mx=max(mx,step)
    return mx

A=(3,-3,0,0); B=(1,2,-1,-2)
assert (deadline([A]),deadline([B]),deadline([B,A]))==(1,0,2)
by=C.defaultdict(set); fixtures=0
for g in I.product(range(-3,4),repeat=4):
    for a in range(-2,3):
        v=survive(a,g)
        assert v==oracle(a,g)
        key=(a,len(g),sum(max(0,x) for x in g),sum(max(0,-x) for x in g))
        by[key].add(v); fixtures+=1
dist=C.Counter()
for a,b in I.product(I.product(range(-2,3),repeat=3),repeat=2):
    d=deadline((a,b)); assert d==oracle_deadline(a,b)
    if deadline((a,)): assert d==1
    dist[d]+=1
print(json.dumps(dict(single=fixtures,summary_buckets=len(by),summary_collisions=sum(len(s)>1 for s in by.values()),two_group=dist),indent=2))
