from itertools import product,accumulate,combinations
from collections import defaultdict,Counter
import json
def direct(x):
    p=(0,*accumulate(x))
    return p[-1],min(p),max(p),max(p[i]-p[j] for i in range(len(p)) for j in range(i,len(p))),max(p[j]-p[i] for i in range(len(p)) for j in range(i,len(p)))
def add(A,B):
    a,l,h,d,u=A;e,m,g,f,v=B
    return a+e,min(l,a+m),max(h,a+g),max(d,f,h-a-m),max(u,v,a+g-l)
out=Counter();c=defaultdict(set);u=Counter();ex={}
for w in product((-1,0,1),repeat=8):
    z=direct(w);u[z]+=1;c[z[:3]].add(z[3:])
    for i in range(1,8):
        A,B=direct(w[:i]),direct(w[i:])
        assert add(A,B)==z
        out['two_split_checks']+=1
    for i,j in combinations(range(1,8),2):
        A,B,C=direct(w[:i]),direct(w[i:j]),direct(w[j:])
        assert add(add(A,B),C)==add(A,add(B,C))==z
        out['three_split_checks']+=1
    q=direct(w[4:]+w[:4])
    out['half_swap_changes_full']+=q!=z
    out['half_swap_same_basic_changes_ordered']+=q[:3]==z[:3] and q[3:]!=z[3:]
    if q[:3]==z[:3] and q[3:]!=z[3:]:ex.setdefault('half_swap',(w,z,q))
print(json.dumps(dict(words=3**8,compact_classes=len(u),basic_classes=len(c),ambiguous_basic_classes=sum(len(v)>1 for v in c.values()),words_in_ambiguous_basic=sum(u[z] for z in u if len(c[z[:3]])>1),counts=dict(out),examples=ex),indent=2))
