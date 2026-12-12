from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from itertools import product
import numpy as np

def bounds(n,e,k,l):
    if k>sum(e) or l>sum(n)-sum(e): return None
    a=min(k,e[0])
    b=min(l,n[1]-e[1])
    return F(a,2*n[0])+F(k-a,2*n[1])-F(b,2*n[1])-F(l-b,2*n[0])

def fixture():
    n=(3,5);e=(2,2)
    for k,l in product(range(5), range(5)):
        alternatives=[F(a-c,6)+F(k-a-l+c,10) for a,c in product(range(3),range(2))
                      if 0<=k-a<=2 and 0<=l-c<=3]
        assert bounds(n,e,k,l)==(max(alternatives) if alternatives else None)

def run():
    fixture()
    p=Path("exotic54/private_predictions.npz")
    assert sha256(p.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(p) as z:
        t,y,prior,cut=(z[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<1640995200
    err=(cut>=prior)!=y
    ns=sorted([(int((y==c).sum()),int(((y==c)&err).sum()),int(c)) for c in (False,True)])
    n,e,cls=map(tuple,zip(*ns))
    base=1-sum(F(a,2*i) for a,i in zip(e,n))
    gap=F(3,5)-base
    assert abs(float(base)-0.5571427244616225)<1e-12
    print("counts",n,e,cls,float(base),float(gap))
    for q in map(lambda p:F(p,100),(55,60,65,75,100)):
        for f in range(q.denominator,sum(n)+1,q.denominator):
            k=int(f*q);l=f-k
            b=bounds(n,e,k,l)
            if b is not None and b>=gap: break
        else: raise AssertionError("no attainable budget")
        prop=gap*sum(n)/(2*q-1)
        print(float(q),f,k,l,float(b),float(prop),f/sum(n))
if __name__=="__main__":
    run()
