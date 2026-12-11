from collections import Counter
from itertools import product
from research.trame_parallel.gram_orientation_reconstruction import signature, tables

def cycle_rank(w):
    edge={tuple(sorted((a,b))) for a,b in zip(w,w[1:]) if a!=b}
    return len(edge)-len(set(w))+1

def run():
    t=tables()
    hist=Counter()
    for w in product(range(4),repeat=8):
        first=False
        for n in range(4,9):
            p=w[:n]
            x,y=t[n]
            d,u=x[signature(p,True)],y[signature(p,False)]
            r=cycle_rank(p)
            assert (d<u)==(r>0)
            if not first and d==1 and d<u:
                hist[r,p[0]==p[-1]]+=1
                first=True
    assert hist=={(1,True):16368,(1,False):3624}
    return hist

if __name__=="__main__":
    print(run())
