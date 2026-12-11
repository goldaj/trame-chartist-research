from collections import Counter
from itertools import product

ALPHABET=range(4)

def signature(w, directed):
    c=[0]*16
    for a,b in zip(w,w[1:]):
        if not directed and a>b:
            a,b=b,a
        c[4*a+b]+=1
    return (w[0],w[-1],*c)

def tables():
    t={}
    for n in range(4,9):
        d=Counter()
        u=Counter()
        for w in product(ALPHABET,repeat=n):
            d[signature(w,True)]+=1
            u[signature(w,False)]+=1
        t[n]=(d,u)
    return t

def cut(w,t,strict=True):
    for n in range(4,len(w)+1):
        a,b=t[n]
        p=w[:n]
        d,u=a[signature(p,True)],b[signature(p,False)]
        assert d<=u
        if d<u and (not strict or d==1):
            return n,d,u
    return 0,0,0

def run():
    t=tables()
    assert cut((0,2,1,0),t)==(4,1,2)
    assert cut((0,2,1,0,3,2,2,2),t)==(4,1,2)
    assert signature((0,1,2,0),False)==signature((0,2,1,0),False)
    a=Counter();b=Counter()
    for w in product(ALPHABET,repeat=8):
        a[cut(w,t)[0]]+=1
        b[cut(w,t,False)[0]]+=1
    assert a=={0:45544,4:6144,5:6144,6:4608,7:2208,8:888}
    assert b=={0:23392,4:6144,5:9216,6:9984,7:9120,8:7680}
    return dict(front=dict(a),loose=dict(b))

if __name__=="__main__":
    print(run())
