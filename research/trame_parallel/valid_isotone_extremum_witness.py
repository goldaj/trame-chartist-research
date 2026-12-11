from collections import Counter
from fractions import Fraction
from itertools import product
from research.trame_parallel.gram_isotone_fusion_break import ALPHABET, cut

def ext(w,k,left):
    q=w[:k][::-1] if left else w[k:]
    a=[Fraction(sum(q[:i]),i) for i in range(1,len(q)+1)]
    v=max(a) if left else min(a)
    return v,{i for i,x in enumerate(a,1) if x==v}

def run():
    hist=Counter()
    for w in product(ALPHABET,repeat=8):
        n,k,_=cut(w)
        if not n:
            continue
        p=w[:n]
        sign=tuple(1 if x>0 else -1 for x in p)
        ex=tuple(x-y for x,y in zip(p,sign))
        test=[]
        for left in (True,False):
            a,A=ext(sign,k,left);b,B=ext(ex,k,left)
            z,_=ext(p,k,left)
            if A&B:
                assert a+b==z
            test.append(bool(A&B))
        assert not all(test)
        hist[tuple(test)]+=1
    assert hist=={(True,False):342,(False,True):358,(False,False):38}
    return hist

if __name__=="__main__":
    print(run())
