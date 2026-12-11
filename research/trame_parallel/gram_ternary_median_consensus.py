"""Reachable roots of full ordered ternary median reductions."""
import json,itertools
from functools import lru_cache

@lru_cache(None)
def roots(word):
    if len(word)==1:return frozenset(word)
    out=set()
    for i in range(1,len(word)-1,2):
        for j in range(i+1,len(word),2):
            for a,b,c in itertools.product(roots(word[:i]),roots(word[i:j]),roots(word[j:])):
                out.add(sorted((a,b,c))[1])
    return frozenset(out)

def find(w, expansion=False):
    for n in (5,7):
        a,b=roots(w[:n-2]),roots(w[:n])
        d=a-b
        if expansion:
            if len(b)>len(a):return n
        elif len(a)>1 and len(b)==1 and b<=a:return n
    return 0

def run():
    n={k:0 for k in (0,5,7)};c=n.copy();transition={};same={};ex=None
    for w in itertools.product(range(4),repeat=7):
        n[find(w)]+=1;c[find(w,True)]+=1
        a,b=roots(w[:5]),roots(w)
        k=f'{len(a)}->{len(b)}';transition[k]=transition.get(k,0)+1
        if len(a)>1 and len(b)==1 and b<=a:
            q=tuple(sorted(w))
            if q in same and same[q][1]==0 and ex is None:ex=[same[q][0],w]
        else:same[tuple(sorted(w))]=(w,0)
    print(json.dumps(dict(contraction=n,expansion=c,matrix=transition,contrast=ex,roots=None if ex is None else [[sorted(roots(w[:5])),sorted(roots(w))] for w in ex]),sort_keys=True,indent=2))
if __name__=="__main__":run()
