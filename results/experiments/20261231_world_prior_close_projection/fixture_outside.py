"""Supplemental geometry-only test after score inspection, no fit."""
from run import project,codes,cb
from itertools import product
state=[project(p,0,-1,1) for p in (-2,0,2)]
count=diff=0
for v in product(range(3),repeat=8):
    a=[state[k] for k in v[:4]]*2
    p=[[state[k]]*3 for k in v[4:]]*2
    x=codes(a,p)[2];y=codes(a,p[1:]+p[:1])[2]
    diff+=cb(x)!=cb(y);count+=1
assert diff==2608 and count==6561
print(count,diff)
