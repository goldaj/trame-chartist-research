from collections import Counter
from itertools import product
from math import factorial, prod

def rank(w):
    f=Counter(w)
    n=len(w)
    size=space=factorial(n)//prod(factorial(k) for k in f.values())
    r=0
    for x in w:
        r+=space*sum(k for y,k in f.items() if y<x)//n
        space=space*f[x]//n
        f[x]-=1
        n-=1
    return r,size

def cut(w, quartiles=True):
    for n in range(5,len(w)+1):
        a,b=rank(w[:n])
        c,d=rank(w[1:n-1])
        if d<6:
            continue
        if quartiles:
            ok=(4*a+2<b and 4*c+2>3*d) or (4*a+2>3*b and 4*c+2<d)
        else:
            ok=(2*a+1-b)*(2*c+1-d)<0
        if ok:
            return n,a,b,c,d
    return 0,0,0,0,0

def run():
    assert cut((3,0,1,2,0))==(5,51,60,0,6)
    assert cut((3,0,1,2,0,2,3))==(5,51,60,0,6)
    assert cut((3,2,1,0,0))[0]==0
    a=Counter();b=Counter()
    for w in product(range(4),repeat=8):
        a[cut(w)[0]]+=1
        b[cut(w,False)[0]]+=1
    assert a=={0:58816,5:512,6:1856,7:2160,8:2192}
    assert b=={0:28528,5:9472,6:14336,7:8440,8:4760}
    return dict(front=dict(a),median=dict(b))

if __name__=="__main__":
    print(run())
