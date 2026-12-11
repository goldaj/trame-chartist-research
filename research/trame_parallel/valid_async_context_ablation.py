from collections import Counter
from itertools import product
from research.trame_parallel.gram_async_context_unique import cut

def key(w,i):
    return w[i-1]//2,int(w[i-2] in (0,3))

def run():
    c=Counter();eligible=covered=correct=0
    for w in product(range(4),repeat=8):
        n,k,_=cut(w)
        if not n:
            continue
        tab={key(w,i):w[i]//2 for i in range(2,n)}
        assert len(tab)==k
        for bit in (0,1):
            t={}
            for b,y in tab.items():
                t.setdefault(b[bit],set()).add(y)
            assert any(len(s)>1 for s in t.values())
        c[n,k]+=1
        if n<8:
            eligible+=1
            q=tab.get(key(w,n))
            if q is not None:
                covered+=1
                correct+=q==w[n]//2
    assert (eligible,covered,correct)==(5440,4352,2176)
    return c,eligible,covered,correct

if __name__=="__main__":
    print(run())
