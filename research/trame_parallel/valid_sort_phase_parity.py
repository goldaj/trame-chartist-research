from itertools import product
from collections import Counter
from research.trame_parallel.gram_sort_phase_flip import cut,frames

def run():
    gaps=Counter()
    match=closed=0
    for w in product(range(4),repeat=8):
        for n in range(4,9):
            p=w[:n]
            a,b=(frames(p,k)[0] for k in (0,1))
            r=tuple(3-x for x in reversed(p))
            assert a==frames(r,n%2)[0] and b==frames(r,1-n%2)[0]
            gaps[a-b]+=1
        n,a,b,_=cut(w)
        if n:
            closed+=1
            match+=int(a>b)==n%2
    assert (closed,match)==(16799,16197)
    assert gaps=={0:50429,1:117404,-1:159847}
    return closed,match,gaps

if __name__=="__main__":
    print(run())
