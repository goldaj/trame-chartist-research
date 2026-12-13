from itertools import product,permutations
from fractions import Fraction as Q
import json
def arg(x):
    m=max(map(abs,x))
    a=[i for i,v in enumerate(x) if abs(v)==m]
    return a[0] if m and len(a)==1 else None
def radius(x,balance):
    k=arg(x)
    if k is None:return Q(0)
    s=1 if x[k]>0 else -1
    r=abs(x[k])
    for i,c in enumerate(x):
        if i==k:continue
        for sign in (-1,1):
            v=(s,-sign,0)
            span=(max(v)-min(v)) if balance else 2
            r=min(r,(s*x[k]-sign*c)/span)
    return r
def fixtures():
    n=0
    for xv in product(range(-3,4),repeat=3):
        x=tuple(map(Q,xv)); k=arg(x)
        for b in (False,True):
            r=radius(x,b)
            assert r==radius(tuple(-v for v in x),b)
            for e in (Q(0),Q(1,2),Q(1),Q(2)):
                V=set(permutations((-e,0,e))) if b else set(product((-e,e),repeat=3))
                grid=[d for d in product((i*Q(1,2) for i in range(-int(2*e),int(2*e)+1)),repeat=3) if not b or sum(d)==0]
                oracle=lambda v:k is not None and all(arg(tuple(y+z for y,z in zip(x,d)))==k for d in v)
                assert oracle(V)==oracle(grid)==(e<r)
                n+=1
    return n
def run():
    data={'2020-03':('-133.3','5.8','477.4'),'2020-04':('-155.1','207.5','72.8'),'2020-05':('93.8','83.2','-181.5')}
    out={}
    for d,val in data.items():
        x=tuple(map(Q,val));k=arg(x);mass=sum(map(abs,x));r=radius(x,True);u=radius(x,False)
        out[d]=dict(leader=('long','short_custody','bank')[k],leader_sign=1 if x[k]>0 else -1,
            balanced_radius_open_usd_bn=float(r),independent_radius_open_usd_bn=float(u),
            balanced_radius_pct_mass=float(100*r/mass),independent_radius_pct_mass=float(100*u/mass))
    print(json.dumps(dict(grid_checks=fixtures(),world=out),indent=2))
if __name__=='__main__':run()
