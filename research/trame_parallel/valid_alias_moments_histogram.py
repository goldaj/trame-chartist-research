from itertools import product
from math import factorial, prod

def solve(n):
    rows=[(a,b,c,n-a-b-c) for a,b,c in product(range(n+1),repeat=3) if a+b+c<=n]
    weight=lambda a: factorial(n)//prod(map(factorial,a))
    exact=near=cases=0
    for a,b in product(rows,repeat=2):
        d=tuple(x-y for x,y in zip(a,b))
        if d[1]+2*d[2]+3*d[3]: continue
        t=d[3]; k=d[2]+3*t
        assert d==(k-t,-2*k+3*t,k-3*t,t)
        if abs(k)>1 or k+t==0: continue
        cases+=1
        w=weight(a)*weight(b)
        near+=w
        if k==0: exact+=w
    return exact,near,cases

assert solve(4)==(32,2768,42)
assert solve(5)==(1200,42480,88)
print({n:solve(n) for n in (4,5)})
