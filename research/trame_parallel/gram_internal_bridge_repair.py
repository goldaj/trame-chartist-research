from collections import Counter
from itertools import product,accumulate

ALPHABET=(-2,-1,1,2)

def costs(w):
    n=len(w)
    left=right=99
    starts=[]
    for i in range(1,n-1):
        for j in range(i,n):
            if j==i and i!=1:
                continue
            if n-j+i<3:
                continue
            c=list(accumulate(w[:i]+w[j:]))
            if c[-1]:
                continue
            d=j-i
            left=min(left,d)
            if min(c)<0:
                continue
            if d<right:
                right=d
                starts=[i]
            elif d==right:
                starts.append(i)
    return left,right,starts

def cut(w,mode="main"):
    for n in range(5,len(w)+1):
        a,b,starts=costs(w[:n])
        if a<b<99 and (mode=="ties" or len(starts)==1) and (mode!="positive" or a>0):
            return n,a,b,min(starts)
    return 0,0,0,0

def run():
    assert cut((1,-2,2,1,-2))==cut((1,-2,2,1,-2,2,1))==(5,0,2,1)
    h=[Counter() for _ in range(3)]
    for w in product(ALPHABET,repeat=8):
        for a,b in zip(h,("main","ties","positive")):
            a[cut(w,b)[0]]+=1
    assert h[0]=={0:61706,5:128,6:816,7:1228,8:1658}
    assert h[1]=={0:61549,5:128,6:816,7:1280,8:1763}
    assert h[2]=={0:62649,6:448,7:972,8:1467}
    return [dict(a) for a in h]

if __name__=="__main__":
    print(run())
