from itertools import product
from research.trame_parallel.gram_modular_forbidden_letter import cut

def full(w):
    s=list(product(range(6),repeat=3))
    for i in range(2,len(w)):
        s=[(a,b,c) for a,b,c in s if (a*w[i-1]+b*w[i-2]+c-w[i])%6==0]
        if not s:
            break
        if i>=4:
            out={(a*w[i]+b*w[i-1]+c)%6 for a,b,c in s}
            if out and min(out)>=4:
                assert len(out)==1
                return i+1,out.pop(),len(s)
    return 0,0,0

def run():
    n=unique=0
    for w in product(range(4),repeat=8):
        k,v,s=full(w)
        assert (k,v)==cut(w)
        k2,v2,_=full(tuple(3-i for i in w))
        assert k==k2
        if k:
            assert v+v2==9
            n+=1
            unique+=s==1
    assert (n,unique)==(9292,7132)
    return n,unique

if __name__=="__main__":
    print(run())
