from collections import Counter
from itertools import product,accumulate
from research.trame_parallel.gram_internal_bridge_repair import ALPHABET,cut

def side_costs(w):
    s=[0,*accumulate(w)]
    z=[99]*4
    for i in range(1,len(w)-1):
        for j in range(i,len(w)):
            if (i==j and i!=1) or len(w)+i-j<3 or s[j]-s[i]!=s[-1]:
                continue
            L=min(s[:i+1])>=0
            R=min(s[j:])>=s[-1]
            for k,ok in enumerate((True,L,R,L and R)):
                if ok:
                    z[k]=min(z[k],j-i)
    return z

def run():
    h=Counter();zero=0
    for w in product(ALPHABET,repeat=8):
        n,a,b,_=cut(w)
        if not n:
            continue
        x,l,r,y=side_costs(w[:n])
        assert (a,b)==(x,y)
        h[l==b,r==b]+=1
        zero+=a==0
    assert h=={(False,True):2338,(True,False):1112,(True,True):151,(False,False):229}
    assert zero==1200
    return h,zero

if __name__=="__main__":
    print(run())
