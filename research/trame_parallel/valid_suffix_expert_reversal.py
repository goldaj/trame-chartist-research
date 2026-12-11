from itertools import product
from collections import Counter

def solve(ks):
    result=Counter();sides=Counter()
    for d in product((-1,0,1),repeat=7):
        mass=4*(2**d.count(0))
        n=next((k for k in range(5,8) if all(sum(d[:k])*sum(d[k-i:k])<0 for i in ks)),0)
        result[n+1 if n else 0]+=mass
        if n:sides[(sum(d[:n])>0)-(sum(d[:n])<0)]+=mass
    return result,sides
if __name__=="__main__":
    r,s=solve((2,3,4))
    assert r=={0:63472,7:768,8:1296}
    assert s=={-1:1032,1:1032}
    assert solve((2,))[0][0]==53464
    print(r,s)
