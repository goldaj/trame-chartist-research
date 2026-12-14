from functools import lru_cache
from itertools import product, permutations
import json
@lru_cache(None)
def brute(a,b):
    return set(permutations((1,)*a+(-1,)*b))
def score(w):
    return sum(a!=b for a,b in zip(w,w[1:]))
def table(a,b):
    out={}
    for r in range(1,a+b+1):
        for first in (-1,1):
            last=first*(-1 if r%2==0 else 1)
            p=(r+(r%2)*first)//2; n=r-p
            if (p<=a if p else a==0) and (n<=b if n else b==0):
                k=first,last
                out[k]=(*((min(out[k][0],r-1),max(out[k][1],r-1)) if k in out else (r-1,r-1)),)
    return out
def bounds(gs):
    d={0:(0,0)}
    for g in gs:
        nxt={}
        for (f,l),(lo,hi) in table(*g).items():
            for prev,(a,b) in d.items():
                z=int(bool(prev) and prev!=f)
                aa,bb=a+lo+z,b+hi+z
                if l in nxt:aa,bb=min(aa,nxt[l][0]),max(bb,nxt[l][1])
                nxt[l]=aa,bb
        d=nxt
    return min(a for a,b in d.values()),max(b for a,b in d.values())
def run():
    gs=[(a,b) for a,b in product(range(4),repeat=2) if a+b]
    for g in gs:
        out={}
        for w in brute(*g):out.setdefault((w[0],w[-1]),[]).append(score(w))
        assert table(*g)=={k:(min(v),max(v)) for k,v in out.items()}
    stats=dict(groups=len(gs),panels=0,ambiguous=0,certified=0,sort_false=0,sort_missed=0,majority_false=0,majority_missed=0)
    for G in product([g for g in gs if sum(g)<=4],repeat=3):
        Lo,Hi=bounds(G)
        w=[score(sum(p,())) for p in product(*(brute(*g) for g in G))]
        assert (Lo,Hi)==(min(w),max(w))
        stats['panels']+=1
        stats['ambiguous']+=int(Lo<3<=Hi)
        stats['certified']+=int(Lo>=3)
        w1=sum(((1,)*a+(-1,)*b for a,b in G),())
        w2=tuple(1 if a>b else -1 for a,b in G if a!=b)
        for k,w in (('sort',w1),('majority',w2)):
            s=score(w)
            stats[k+'_false']+=int(s>=3>Lo)
            stats[k+'_missed']+=int(Lo>=3>s)
    stats['fixture']=[bounds([(3,0),(0,3)]),bounds([(2,1),(1,2)])]
    assert stats['fixture'][0]!=stats['fixture'][1]
    return stats
if __name__=="__main__":
    print(json.dumps(run(),indent=2))
