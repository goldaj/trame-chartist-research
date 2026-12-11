from collections import Counter
from itertools import product

T=((0,1,-2,-2),(-1,0,1,-2),(2,-1,0,1),(2,2,-1,0))

def features(w):
    a,b=w[::2],w[1::2]
    v=[T[x][y] for x,y in zip(a,b)]
    z=sum(v)
    slack=min((z-x)*(1 if z>0 else -1) for x in v)
    return sorted(a)==sorted(b),z,slack

def close(w, robust=True):
    for n in (6,8):
        if len(w)<n:
            break
        balanced,z,slack=features(w[:n])
        if balanced and z and (slack>0 or not robust):
            return n,z,slack
    return 0,0,0

def run():
    assert close((0,2,2,1,1,0,0,0))==(6,-4,2)
    assert close((0,3,3,1,1,0,0,0))==(0,0,0)
    assert close((0,3,3,1,1,0,0,0),False)[0]==6
    assert close((0,2,2,1,1,0,3,2))==(6,-4,2)
    a=Counter();b=Counter()
    for w in product(range(4),repeat=8):
        a[close(w)[0]]+=1
        b[close(w,False)[0]]+=1
    assert dict(a)=={0:64768,6:384,8:384}
    assert dict(b)=={0:64096,6:768,8:672}
    return dict(front=dict(a),no_jackknife=dict(b))

if __name__=="__main__":
    print(run())
