from fractions import Fraction as F
from itertools import product,combinations
import json
Z=[F(x,4) for x in (1,2,3)]
def margin(r,sign):
    # Each affine margin uses its favourable independent interior error.
    col=[(1+s*x,-s*(1-t),-s*t) for t,x,s in zip(Z,r,sign)]
    lines=[(F(-1),F(1),F(0)),(F(1),F(1),F(0)),(F(-1),F(0),F(1)),(F(1),F(0),F(1))]
    lines+= [tuple(x-y for x,y in zip(u,v)) for u,v in combinations(col,2)]
    pts=set()
    for (a,b,c),(d,e,f) in combinations(lines,2):
        det=b*f-c*e
        if det:
            x=(c*d-a*f)/det;y=(a*e-b*d)/det
            if abs(x)<=1 and abs(y)<=1:pts.add((x,y))
    assert len(pts)>=4
    return max(min(a+b*x+c*y for a,b,c in col) for x,y in pts)
s=(1,-1,1)
grid=[F(i,2) for i in range(-3,4)]
assert margin((F(-3,2),F(3,2),F(-3,2)),s)==F(-1,2)
assert margin((3,-3,3),s)>0
assert all(a*b>2 for a,b in zip(s,(3,-3,3)))
n={'marginal':0,'joint_strict':0,'joint_only_equality':0,'robust':0}
for r in product(grid,repeat=3):
    v=margin(r,s)
    assert v==margin(tuple(-x for x in r),tuple(-a for a in s))
    m=min(x*a for x,a in zip(r,s))
    n['marginal']+=m+2>0
    n['joint_strict']+=v>0
    n['joint_only_equality']+=v==0
    n['robust']+=m-2>0
assert n['joint_strict']<=n['marginal']
print(json.dumps(n,sort_keys=True))
