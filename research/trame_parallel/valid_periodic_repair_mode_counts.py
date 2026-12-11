from itertools import product
from collections import Counter
from research.trame_parallel.gram_periodic_repair_disjoint import cut

def templates(w,k):
    pool=[sum((x!=p[i%k])<<i for i,x in enumerate(w)) for p in product(range(4),repeat=k)]
    c=min(x.bit_count() for x in pool)
    p=[x for x in pool if x.bit_count()==c]
    u=0
    for x in p:
        u|=x
    return c,u,len(p)

def run():
    h=Counter()
    for w in product(range(4),repeat=8):
        n,c,u,v=cut(w)
        if not n:
            continue
        a,i,j=templates(w[:n],2)
        b,k,l=templates(w[:n],3)
        assert a==b==c and i==u and k==v and not i&k
        h[n,c,j,l]+=1
    assert h=={(6,2,1,4):1152,(7,2,1,2):192,(8,2,1,1):24,(8,3,1,2):144}
    return h

if __name__=="__main__":
    print(run())
