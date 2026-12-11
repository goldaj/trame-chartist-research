from collections import Counter
from itertools import product
from research.trame_parallel.gram_endpoint_game_sign import cut, ALPHABET

def parity(w):
    for n in (4,6,8):
        if len(w)<n:
            break
        delta=w[0]-w[n-1]
        s=sum(x if i%2==0 else -x for i,x in enumerate(w[:n]))
        if delta*s<0:
            return n
    return 0

def run():
    c=Counter()
    for w in product(ALPHABET,repeat=8):
        n=cut(w)[0]
        p=parity(w)
        if n:
            assert p and p<=n
        c[n,p]+=1
    assert sum(v for (n,p),v in c.items() if p)==22430
    assert sum(v for (n,p),v in c.items() if 0<p<n)==103
    assert sum(v for (n,p),v in c.items() if 0<n==p)==6227
    return c

if __name__=="__main__":
    print(run())
