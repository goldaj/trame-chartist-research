from collections import Counter
from itertools import product

def read(w,a,b):
    d={}
    for i in range(2,len(w)):
        key=(w[i-a]//2,int(w[i-b] in (0,3)))
        y=w[i]//2
        if key in d and d[key]!=y:
            return False,0,0
        d[key]=y
    return True,len(d),sum(d.values())

def cut(w,strict=True):
    for n in range(6,len(w)+1):
        p=w[:n]
        ok,k,v=read(p,1,2)
        if ok and k>=3 and not read(p,1,1)[0] and not read(p,2,2)[0] and (not strict or not read(p,2,1)[0]):
            return n,k,v
    return 0,0,0

def run():
    assert cut((0,0,2,1,0,0))==cut((0,0,2,1,0,0,3,2))==(6,3,1)
    h=Counter();u=Counter()
    for w in product(range(4),repeat=8):
        h[cut(w)[0]]+=1
        u[cut(w,False)[0]]+=1
    assert h=={0:59320,6:3584,7:1856,8:776}
    assert u=={0:58224,6:4736,7:1920,8:656}
    return dict(front=dict(h),reciprocal=dict(u))

if __name__=="__main__":
    print(run())
