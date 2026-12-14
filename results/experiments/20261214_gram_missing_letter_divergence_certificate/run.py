from itertools import product,combinations
from collections import Counter
import json

def at(w):
    n=len(w);s=e=sw=ew=0
    for i,x in enumerate(w,1):
        a=2*i-n-1
        if x is None:e+=1;ew+=abs(a)
        else:s+=x;sw+=a*x
    if s>e and sw< -ew:return -1
    if s< -e and sw>ew:return 1
    return 0
def parse(w):
    for n in range(4,len(w)+1):
        s=at(w[:n])
        if s:return n,s
    return 0,0
def fills(w):
    j=[i for i,x in enumerate(w) if x is None]
    for vs in product((-1,0,1),repeat=len(j)):
        u=list(w)
        for i,v in zip(j,vs):u[i]=v
        yield tuple(u)
def main():
    out={};fixture=None
    for gaps in (1,2):
        c=Counter()
        for i in combinations(range(8),gaps):
            for u in product((-1,0,1),repeat=8-gaps):
                it=iter(u);w=tuple(None if j in i else next(it) for j in range(8))
                n,s=parse(w);zero=parse(tuple(0 if x is None else x for x in w))
                c["words"]+=1
                c["zero_closes"]+=bool(zero[0]);c["robust_closes"]+=bool(n)
                for k in range(4,9):
                    ends={at(z) for z in fills(w[:k])}
                    sol=next(iter(ends)) if len(ends)==1 else 0
                    assert at(w[:k])==sol
                    assert parse(w[:k])==((n,s) if 0<n<=k else (0,0))
                assert parse(tuple(None if x is None else -x for x in w))==(n,-s)
                if n:
                    assert 0<zero[0]<=n
                    c["delayed_vs_zero"]+=zero[0]<n
                    c["diff_sign_vs_zero_first"]+=zero[1]!=s
                    q={parse(z) for z in fills(w)}
                    assert all(0<j<=n for j,t in q)
                    c["not_exact_first_for_all"]+=q!={(n,s)}
                    if q!={(n,s)} and fixture is None:fixture=dict(word=w,robust=(n,s),possible_first=sorted(q))
        out[gaps]=dict(c)
    print(json.dumps(dict(metrics=out,example=fixture),indent=2))
if __name__=="__main__":main()
