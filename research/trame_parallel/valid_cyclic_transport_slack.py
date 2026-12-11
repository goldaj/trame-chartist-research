from itertools import product
from collections import Counter
def classify(w):
    for n in (3,4):
        a,b=w[:n],w[n:2*n]
        lo=0;c=[0]*n
        for t in range(3):
            x=[u>t for u in a];y=[u>t for u in b]
            lo+=abs(sum(x)-sum(y))
            for r in range(n):
                c[r]+=sum(x[i]!=y[(i+r)%n] for i in range(n))
        best=min(c)
        if sum(x<c[0] for x in c)==1 and best>lo:return (2*n,lo,best-lo)
    return 0,0,0
if __name__=="__main__":
    n=Counter();r=Counter();lo=0
    for w in product(range(4),repeat=8):
        d,l,q=classify(w)
        n[d]+=1
        if d:r[q]+=1;lo+=l==0
    assert n=={0:63406,6:192,8:1938} and r=={2:2036,4:94} and lo==742
    print(n,r,lo)
