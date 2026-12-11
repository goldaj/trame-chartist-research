from collections import Counter
from itertools import product

def repair(w,k):
    c=u=f=0
    for j in range(k):
        ids=list(range(j,len(w),k))
        a=Counter(w[i] for i in ids)
        m=max(a.values())
        modes=[x for x,v in a.items() if v==m]
        c+=len(ids)-m
        for i in ids:
            if w[i] not in modes:
                u|=1<<i
                f|=1<<i
            elif len(modes)>1:
                u|=1<<i
    return c,u,f

def cut(w,mode="main"):
    for n in range(6,len(w)+1):
        a,b,c=repair(w[:n],2)
        d,e,f=repair(w[:n],3)
        ok=a==d and a>0
        if mode=="main":
            ok=ok and not b&e
        if mode=="forced":
            ok=ok and c and f and not c&f
        if ok:
            return n,a,b,e
    return 0,0,0,0

def run():
    assert cut((1,1,0,1,0,0,0))==cut((1,1,0,1,0,0,0,2))==(7,2,33,82)
    h=[Counter() for _ in range(3)]
    for w in product(range(4),repeat=8):
        for a,b in zip(h,("main","tie","forced")):
            a[cut(w,b)[0]]+=1
    assert h[0]=={0:64024,6:1152,7:192,8:168}
    assert h[1]=={0:28240,6:24192,7:7536,8:5568}
    assert h[2]=={0:53416,7:6336,8:5784}
    return [dict(a) for a in h]

if __name__=="__main__":
    print(run())
