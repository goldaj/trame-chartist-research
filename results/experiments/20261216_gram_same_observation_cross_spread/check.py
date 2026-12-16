from itertools import product
from collections import Counter
import json
n=5
def state(delays,o):
    seen=tuple(i for i,d in enumerate(delays) if i+d<=o)
    return seen, max(seen,default=-1), max(seen,key=lambda i:(i+delays[i],i),default=-1)
D=list(product(range(3),repeat=n))
def walk(path):
    v=[0]
    for x in path:v.append(v[-1]+x)
    return v
P=[walk(a) for a in product((-1,1),repeat=n-1)]
out={}
for o in (1,2,3,4):
    c=Counter(); S=[state(d,o) for d in D]
    for A,ia,ra in S:
        for B,ib,rb in S:
            c["delay_pairs"]+=1
            if min(ia,ib)<0: continue
            c["both_known"]+=1
            u=max(set(A)&set(B),default=-1)
            c["same_age"]+=ia==ib
            c["common"]+=u>=0
            c["backtrack"]+=u>=0 and u<min(ia,ib)
            c["staler_arrival"]+=(ra<ia or rb<ib)
            for x in P:
                c["naive_observation_ghost"]+=x[ia]!=x[ib]
                c["naive_arrival_ghost"]+=x[ra]!=x[rb]
                if u>=0:
                    xa=[v if i in A else 100+i for i,v in enumerate(x)]
                    xb=[v if i in B else -100-i for i,v in enumerate(x)]
                    assert xa[u]==xb[u]
    out[o]=dict(c)
print(json.dumps(out,indent=2))
