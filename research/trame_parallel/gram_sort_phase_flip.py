from collections import Counter
from itertools import product

def frames(w,phase):
    w=list(w)
    r=s=0
    while any(a>b for a,b in zip(w,w[1:])):
        for j in range(phase,len(w)-1,2):
            if w[j]>w[j+1]:
                w[j],w[j+1]=w[j+1],w[j]
                s+=1
        phase^=1
        r+=1
    return r,s

def cut(w,mode="main"):
    last=0
    for n in range(4,len(w)+1):
        a,u=frames(w[:n],0)
        b,v=frames(w[:n],1)
        assert u==v
        d=(a>b)-(a<b)
        if d and (mode=="any" or d*last<0):
            return n,a,b,u
        if d:
            last=d
    return 0,0,0,0

def run():
    assert frames((1,0,1,1),0)==(1,1) and frames((1,0,1,1),1)==(2,1)
    assert cut((1,0,1,1,0))==cut((1,0,1,1,0,0,2))==(5,4,3,4)
    h=Counter();u=Counter()
    for w in product(range(4),repeat=8):
        h[cut(w)[0]]+=1
        u[cut(w,"any")[0]]+=1
    assert h=={0:48737,5:4480,6:3840,7:5040,8:3439}
    assert u=={0:1098,4:51200,5:7104,6:3536,7:1744,8:854}
    return dict(front=dict(h),first_gap=dict(u))

if __name__=="__main__":
    print(run())
