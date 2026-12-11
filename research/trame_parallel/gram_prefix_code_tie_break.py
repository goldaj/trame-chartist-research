from collections import Counter
from itertools import product

PROFILES=tuple(p for p in product(range(1,4),repeat=4) if sum(2**(3-x) for x in p)==8)

def optimal(c):
    score=[sum(a*b for a,b in zip(c,p)) for p in PROFILES]
    k=min(score)
    return k,tuple(p for p,s in zip(PROFILES,score) if s==k)

def cut(w,mode="main"):
    count=[0]*4
    for i,x in enumerate(w,1):
        p=count[:]
        count[x]+=1
        if not all(p):
            continue
        c,a=optimal(p)
        d,b=optimal(count)
        lost=any(x not in b for x in a)
        ok=len(a)>1 and len(b)==1 and b[0][x]==1 and lost
        if mode=="any_loss":
            ok=lost
        if mode=="any_unique":
            ok=len(a)>1 and len(b)==1
        if ok:
            return i,len(a),d-c
    return 0,0,0

def run():
    assert len(PROFILES)==13
    assert cut((3,2,1,1,0,0,0,1))==cut((3,2,1,1,0,0,0,3))==(7,3,1)
    h=[Counter() for _ in range(3)]
    for w in product(range(4),repeat=8):
        for a,b in zip(h,("main","any_loss","any_unique")):
            a[cut(w,b)[0]]+=1
    assert h[0]=={0:56896,7:8640}
    assert h[1]=={0:39736,6:15360,7:8640,8:1800}
    assert h[2]=={0:39976,7:23040,8:2520}
    return [dict(a) for a in h]

if __name__=="__main__":
    print(run())
