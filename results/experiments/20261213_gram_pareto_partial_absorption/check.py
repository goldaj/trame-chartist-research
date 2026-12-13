from collections import Counter
from functools import lru_cache
from fractions import Fraction
import json

def audit(q):
    letters=tuple((a,b) for a in range(q) for b in range(q))
    k=len(letters)
    def dom(a,b):
        return a[0]>=b[0] and a[1]>=b[1]
    @lru_cache(None)
    def successor(f):
        M=tuple(max((v[j] for v in f),default=-1) for j in (0,1))
        m=Counter()
        for v in letters:
            if any(dom(a,v) for a in f):
                m[f]+=1
                continue
            kept=tuple(a for a in f if not dom(v,a))
            if dom(M,v) and len(f)-len(kept)>=2 and kept:
                m[None]+=1
                continue
            new=tuple(sorted((*kept,v)))
            old_area=sum(any(dom(a,x) for a in f) for x in letters)
            new_area=sum(any(dom(a,x) for a in new) for x in letters)
            assert new_area>old_area
            m[new]+=1
        assert sum(m.values())==k
        return m
    @lru_cache(None)
    def ever(front):
        ns=successor(front)
        esc=k-ns[front]
        if not esc:return Fraction(0)
        return (ns[None]+sum(p*ever(f) for f,p in ns.items() if f is not None and f!=front))/esc
    assert ever(((q-1,q-1),))==0
    lim=ever(())
    living=Counter({():1});out={}
    for i in range(1,61):
        n=Counter()
        for f,count in living.items():
            for nf,m in successor(f).items():
                if nf is not None:n[nf]+=count*m
        living=n
        if i in (5,12,24,60):
            wins=k**i-sum(n.values())
            assert (i!=5 or wins=={3:324,4:11400}[q])
            p=Fraction(wins,k**i)
            assert p<=lim
            out[i]=float(p)
    return dict(cumulative=out,ever=float(lim),ever_exact=str(lim),states=successor.cache_info().currsize)

print(json.dumps({q:audit(q) for q in (3,4)},indent=2))
