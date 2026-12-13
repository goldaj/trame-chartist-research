from itertools import product,combinations
from functools import lru_cache
from collections import Counter
import json
@lru_cache(None)
def tests(w):
    n=len(w);s=sum(w);k=n//3
    if n<6 or not s or -1 not in w or 1 not in w:return (False,False,False)
    u=1 if s>0 else -1
    signed=[u*x for x in w];A=u*s
    maximum=max(sum(signed[i:i+j]) for j in range(1,k+1) for i in range(n-j+1))
    first=A>max(signed)
    burst=A>maximum
    worst=sum(sorted((a for a in signed if a>0),reverse=True)[:k])
    arbitrary=A>worst
    def direct(choices):return all(u*sum(w[i] for i in range(n) if i not in choice)>0 for choice in choices)
    assert burst==direct(range(i,i+j) for j in range(1,k+1) for i in range(n-j+1))
    assert arbitrary==direct(chain(n,k))
    assert not arbitrary or burst
    assert not burst or first
    return first,burst,arbitrary
def chain(n,k):
    for j in range(1,k+1): yield from combinations(range(n),j)
def first(w):
    return tuple(next((i for i in range(6,len(w)+1) if tests(w[:i])[j]),0) for j in range(3))
def run():
    counts=[Counter() for _ in range(3)];hist={};splits=Counter();examples={}
    for w in product((-1,0,1),repeat=9):
        cuts=first(w)
        for j,c in enumerate(cuts):
            counts[j][c]+=1
            if c: assert first(w[:c])[j]==c and first(w[:c-1])[j]==0
        for k,o,p in (("unit_vs_burst",0,1),("burst_vs_arbitrary",1,2)):
            if cuts[o]!=cuts[p]:
                splits[k]+=1;examples.setdefault(k,dict(word=w,cuts=cuts))
        h=(w.count(-1),w.count(0),w.count(1))
        v=hist.setdefault(h,{})
        v.setdefault(tests(w)[1],w)
    mixed=[(h,v) for h,v in hist.items() if len(v)==2]
    h,v=sorted(mixed)[0]
    print(json.dumps(dict(words=3**9,counts=counts,differences=splits,examples=examples,
                          mixed_histograms=len(mixed),fixture=dict(hist=h,accept=v[True],reject=v[False])),indent=2))
if __name__=="__main__":run()
