from collections import Counter
from itertools import product

def warp(a,b,penalty=1):
    z={}
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            cand=[(0,0,0)] if i==j==0 else []
            for u,v,p in ((i-1,j-1,0),(i-1,j,penalty),(i,j-1,penalty)):
                if (u,v) in z:
                    c,lo,hi=z[u,v]
                    cand.append((c+p,lo,hi))
            k=min(c for c,_,_ in cand)
            same=[(lo,hi) for c,lo,hi in cand if c==k]
            z[i,j]=(k+2*abs(x-y),min(lo for lo,_ in same)+i-j,max(hi for _,hi in same)+i-j)
    return z[len(a)-1,len(b)-1]

def cut(w,strict=True,penalty=1):
    for n in (3,4):
        if len(w)<2*n:
            break
        a,b=w[:n],w[n:2*n]
        c,l,r=warp(a,b,penalty)
        d=2*sum(abs(x-y) for x,y in zip(a,b))
        if l<0<r and (c<d or not strict):
            return 2*n,c,l,r,d
    return 0,0,0,0,0

def run():
    assert cut((2,0,2,0,2,0))==cut((2,0,2,0,2,0,3,1))==(6,10,-2,2,12)
    a=Counter();b=Counter()
    for w in product(range(4),repeat=8):
        a[cut(w)[0]]+=1
        b[cut(w,False)[0]]+=1
    assert a=={0:64594,6:224,8:718}
    assert b=={0:61686,6:1184,8:2666}
    return dict(front=dict(a),no_diagonal_guard=dict(b))

if __name__=="__main__":
    print(run())
