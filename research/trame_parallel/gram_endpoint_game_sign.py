from collections import Counter
from functools import lru_cache
from itertools import product

ALPHABET=(-2,-1,1,2)

def values(w):
    @lru_cache(None)
    def f(i,j):
        if i>j:
            return 0
        return max(w[i]-f(i+1,j),w[j]-f(i,j-1))
    return w[0]-f(1,len(w)-1),w[-1]-f(0,len(w)-2)

def cut(w, mode="main"):
    for n in range(4,len(w)+1):
        p=w[:n]
        if p[0]==p[-1]:
            continue
        a,b=values(p)
        opt=max(a,b)
        greedy=a if p[0]>p[-1] else b
        if opt>0 and (greedy<opt if mode=="regret" else greedy<=0 if mode=="ties" else greedy<0):
            return n,opt,greedy,int(a>b)
    return 0,0,0,0

def run():
    assert cut((-1,1,-2,-2))==(4,2,-2,0)
    assert cut((-1,1,-2,-2,2,1))==(4,2,-2,0)
    assert values((-1,1,-2,-2,-2,-2))==(-2,2)
    assert values((-1,-2,1,-2,-2,-2))==(4,2)
    h=[Counter() for _ in range(3)]
    for w in product(ALPHABET,repeat=8):
        for a,b in zip(h,("main","regret","ties")):
            a[cut(w,b)[0]]+=1
    assert h[0]=={0:59206,4:3072,6:1968,8:1290}
    assert h[1]=={0:56555,4:3584,6:3040,8:2357}
    assert h[2]=={0:57950,4:3584,6:2400,8:1602}
    return [dict(a) for a in h]

if __name__=="__main__":
    print(run())
