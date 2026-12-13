from itertools import product
from collections import defaultdict
W=list(product((-1,1), repeat=5))
def marg(x):
    return sum(s>0 for s in x),sum(x[i]!=x[i-1] for i in range(1,5))
def token(a,b):
    ix=[i for i in (1,2,3) if a[i]!=a[i-1]]
    return sum(b[i+1] for i in ix),sum(b[i-1] for i in ix)
B=defaultdict(list)
different=0
for a in W:
    for b in W:
        r,w=token(a,b)
        B[(*marg(a),*marg(b),w)].append(r)
        different+=r!=w
mixed=[v for v in B.values() if len(set(v))>1]
assert (len(B),len(mixed),sum(map(len,mixed)),different)==(504,148,480,496)
print(dict(n=len(W)**2, groups=len(B), mixed=len(mixed), n_mixed=sum(map(len,mixed)), different=different))
