from collections import Counter
from itertools import product

ALPHABET=(-2,-1,1,2)

def pav(w):
    b=[]
    for x in w:
        b.append((x,1))
        while len(b)>=2:
            a,n=b[-2]
            c,m=b[-1]
            if a*m<c*n:
                break
            b[-2:]=[(a+c,n+m)]
    out=set()
    k=0
    for _,n in b[:-1]:
        k+=n
        out.add(k)
    return out

def cut(w,mode="main"):
    for n in range(4,len(w)+1):
        p=w[:n]
        s=tuple(1 if x>0 else -1 for x in p)
        e=tuple(x-y for x,y in zip(p,s))
        a,b,c=pav(p),pav(s),pav(e)
        q=a-(b|c) if mode!="one" else a-(b&c)
        if q:
            return n,min(q),len(q)
    return 0,0,0

def run():
    assert cut((-1,-2,-1,1,-2,-2))==cut((-1,-2,-1,1,-2,-2,1,2))==(6,2,1)
    h=Counter();u=Counter()
    for w in product(ALPHABET,repeat=8):
        n,j,q=cut(w)
        if n:
            assert q==1
        h[n]+=1
        u[cut(w,"one")[0]]+=1
    assert h=={0:64798,6:224,7:172,8:342}
    assert u=={0:14068,4:25344,5:8000,6:7824,7:5524,8:4776}
    return dict(front=dict(h),one_missing=dict(u))

if __name__=="__main__":
    print(run())
