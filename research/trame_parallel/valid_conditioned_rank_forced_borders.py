from collections import Counter
from itertools import product
from research.trame_parallel.gram_conditioned_permutation_rank import rank, cut

def run():
    tally=Counter()
    for w in product(range(4),repeat=8):
        n,a,b,c,d=cut(w)
        if not n:
            continue
        x=sorted(w[1:n-1])
        lo,_=rank([w[0],*x,w[n-1]])
        hi,_=rank([w[0],*reversed(x),w[n-1]])
        assert lo<=a<=hi
        forced=4*hi+2<b if 4*a+2<b else 4*lo+2>3*b
        tally[n,forced]+=1
    assert tally=={(5,True):512,(6,True):1216,(6,False):640,(7,True):848,(7,False):1312,(8,True):2044,(8,False):148}
    return tally

if __name__=="__main__":
    print(run())
