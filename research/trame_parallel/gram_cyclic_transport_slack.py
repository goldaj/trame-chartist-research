from itertools import product
from collections import Counter

def cycle(a,b):
    lim=sum(abs(x-y) for x,y in zip(sorted(a),sorted(b)))
    c=[sum(abs(x-b[(i+r)%len(b)]) for i,x in enumerate(a)) for r in range(len(b))]
    good=[i for i in range(1,len(c)) if c[i]<c[0]]
    return lim,c,good

def cut(w,guard=True):
    for n in (3,4):
        lo,c,sel=cycle(w[:n],w[n:2*n])
        if sel and min(c)>lo and (not guard or len(sel)==1):
            return 2*n,sel[0]
    return 0,-1

if __name__=="__main__":
    assert cycle((1,3,0),(3,1,0))==(0,[4,6,2],[2])
    c=Counter();q=0
    for w in product(range(4),repeat=8):
        c[cut(w)[0]]+=1
        q+=cut(w,False)[0]>0
    assert c=={0:63406,6:192,8:1938} and q==6654
    print(c,q)
