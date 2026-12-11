from itertools import product
from collections import Counter

def track(w):
    up=[0]*4
    down=[0]*4
    for x in w:
        up[x]=1+max(up[:x+1])
        down[x]=1+max(down[x:])
        yield max(up)-max(down)

def run():
    assert list(track((0,1,1,0,0)))==[0,1,1,0,-1]
    h=Counter();sides=[0,0];unrestricted=0
    for w in product(range(4),repeat=8):
        d=list(track(w))
        assert not any(a*b<0 for a,b in zip(d,d[1:]))
        m=next((i for i in range(4,8) if d[i-1]==0 and d[i]*d[i-2]<0),None)
        if m is not None:
            h[m+1]+=1
            sides[d[m]>0]+=1
        z=0;ok=False
        for i,k in enumerate(d):
            ok |= i>=4 and z*k<0
            if k:z=k
        unrestricted+=ok
    assert dict(h)=={5:4352,6:5440,7:4080,8:3496}
    assert unrestricted==24110 and sides==[8684,8684]
    print(dict(h),sides,unrestricted)

if __name__=="__main__":
    run()
