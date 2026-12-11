from itertools import product
from collections import Counter
from research.trame_parallel.gram_gap_contraction_flip import ALPHABET,cut,counts

def run():
    h=Counter()
    for w in product(ALPHABET,repeat=8):
        n,a,b,c=cut(w)
        q=[(x>0)-(x<0) for x in w[:n] if abs(x)==2]
        if n:
            assert counts(q)[0]==(q[0]+q[-1])//2
            assert a==-b and abs(a)==1 and c==2
            h[n,abs(sum(q))]+=1
    assert h=={(7,1):32,(8,1):80,(8,0):8,(8,2):24}
    return h

if __name__=="__main__":
    print(run())
