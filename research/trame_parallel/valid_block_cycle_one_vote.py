from math import factorial,prod
from collections import Counter
from itertools import combinations_with_replacement,product
from research.trame_parallel.gram_nontransitive_block_samples import margin

def run():
    g=list(combinations_with_replacement(range(6),3))
    total=equal=five=0
    for a,b,c in product(g,repeat=3):
        q=(margin(a,b),margin(b,c),margin(c,a))
        if min(q)<=0:
            continue
        w=2*prod(factorial(3)//prod(factorial(v) for v in Counter(x).values()) for x in (a,b,c))
        total+=w
        assert min(q)==1
        robust=True
        for x,y,z in ((a,b,c),(b,c,a),(c,a,b)):
            for i in range(3):
                u=x[:i]+x[i+1:]
                robust&=margin(u,y)>0 and margin(z,u)>0
        assert not robust
        equal+=w*(sum(a)==sum(b)==sum(c))
        five+=w*(len(set(a+b+c))==5)
    assert (total,equal,five)==(13824,2052,8100)
    return total,equal,five

if __name__=="__main__":
    print(run())
