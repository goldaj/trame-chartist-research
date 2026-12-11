from collections import Counter
from itertools import product

ALPHABET=(-2,-1,1,2)

def counts(w):
    a=b=0
    prev=0
    for x in w:
        if x and x!=prev:
            a+=x
            b+=1
        prev=x
    return a,b

def cut(w,mode="main"):
    for n in range(5,len(w)+1):
        p=tuple(x//2 if abs(x)==2 else 0 for x in w[:n])
        q=tuple(x for x in p if x)
        a,u=counts(p)
        b,v=counts(q)
        T=sum(q)
        ok=a*b<0
        if mode=="any_shift":ok=a!=b
        if mode=="neutral":ok=ok and T==0
        if ok:
            return n,a,b,u-v
    return 0,0,0,0

def run():
    assert cut((-2,2,-1,2,-1,2,-2))==cut((-2,2,-1,2,-1,2,-2,2))==(7,1,-1,2)
    h=[Counter() for _ in range(3)]
    for w in product(ALPHABET,repeat=8):
        for a,b in zip(h,("main","any_shift","neutral")):
            a[cut(w,b)[0]]+=1
    assert h[0]=={0:65392,7:32,8:112}
    assert h[1]=={0:31264,5:16896,6:6400,7:5824,8:5152}
    assert h[2]=={0:65520,8:16}
    return [dict(a) for a in h]

if __name__=="__main__":
    print(run())
