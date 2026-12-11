from itertools import product
from collections import Counter

def vote(h,t):
    s=h[-1]
    a=sum(x==s and y==t for x,y in zip(h,h[1:]))
    b=h[:-1].count(s);c=h.count(t)
    return (2*a+1)*(2*len(h)+4)-(2*c+1)*(2*b+4)

def cut(w):
    for n in range(5,9):
        h=w[:n-1];t=w[n-1]
        if vote(h,t)<=0:continue
        missed=[i for i in range(1,len(h)-1) if vote(h[:i]+h[i+1:],t)<0]
        if len(missed)==1:return n,missed[0]
    return 0,-1

if __name__=="__main__":
    assert cut((1,1,0,0,0,1,0,1))==(5,2)
    a=Counter(cut(w)[0] for w in product(range(4),repeat=8))
    assert a=={0:53272,5:3840,6:1728,7:2976,8:3720}
    print(a)
