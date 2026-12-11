from itertools import product
from functools import lru_cache

def fifo(x, ttl):
    q=[]; n=0
    for t,e in enumerate(x):
        q=[i for i in q if t-i<=ttl]
        if e==1: q.append(t)
        if e==2 and q: q.pop(0); n+=1
    return n

def optimal(x, ttl):
    @lru_cache(None)
    def g(t, q):
        if t==len(x): return 0
        q=tuple(i for i in q if t-i<=ttl)
        if x[t]==1: return g(t+1,q+(t,))
        p=g(t+1,q)
        if x[t]==2:
            for k in range(len(q)):
                p=max(p,1+g(t+1,q[:k]+q[k+1:]))
        return p
    return g(0,())

if __name__=="__main__":
    n=0
    for x in product(range(3),repeat=8):
        for ttl in range(1,5):
            for t in (4,8):
                assert fifo(x[:t],ttl)==optimal(x[:t],ttl)
                n+=1
    print(n)
