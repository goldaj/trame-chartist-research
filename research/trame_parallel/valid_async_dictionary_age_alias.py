from collections import Counter
from itertools import product
from research.trame_parallel.gram_async_dictionary_lz import cut, readings

def token(w):
    n,s,a,_=cut(w)
    if not n:
        return 0,0,0,0
    j=readings(w[:n])[2]
    age=next(i for i,v in enumerate(reversed(j),0) if v)
    return n,s,a,age

def run():
    c=Counter()
    for w in product(range(4),repeat=8):
        out=token(w)
        for mask in (1,2,3):
            assert out==token(tuple(x^mask for x in w))
        if out[0]:
            c[out[0],out[3]]+=1
    assert c=={(4,1):4096,(6,1):5376,(7,1):192,(7,2):160,(8,1):1544}
    return c

if __name__=="__main__":
    print(run())
