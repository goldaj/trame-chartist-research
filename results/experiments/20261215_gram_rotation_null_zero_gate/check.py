from itertools import product
from collections import Counter
import json

def pair(A,B):
    return sum(a<0<b for a,b in zip(A,B)),sum(a>0>b for a,b in zip(A,B))

def rank(P):
    x,y=P[0];Q=list({(a-x,b-y) for a,b in P}-{(0,0)})
    if not Q:return 0
    a,b=Q[0]
    return 2 if any(a*d!=b*c for c,d in Q) else 1

assert rank([(0,0)]*2)==0 and rank([(0,1),(0,3)])==1 and rank([(0,0),(1,0),(0,1)])==2
S=Counter()
W=list(product((-1,0,1),repeat=5))
for A,B in product(W,repeat=2):
    ap=A.count(1);an=A.count(-1);bp=B.count(1);bn=B.count(-1)
    Q=[];Z=[]
    for r in range(5):
        b=B[r:]+B[:r];u,v=pair(A,b)
        z=sum(a>0 and b0==0 for a,b0 in zip(A,b))-sum(a==0 and b0>0 for a,b0 in zip(A,b))
        assert u-v==bp-ap+z
        Q.append((u,v));Z.append(z)
    assert sum(u for u,v in Q)==an*bp and sum(v for u,v in Q)==ap*bn
    k=rank(Q);S["cases"]+=1;S[f"rank_{k}"]+=1;S["difference_varies"]+=len(set(Z))>1
    binary=0 not in A and 0 not in B
    if binary:
        S["binary_cases"]+=1;assert len(set(Z))==1 and k<=1
    if not any(A) or not any(B):
        S["one_source_flat"]+=1;assert k==0
    sub=[[q for q,w in zip(Q,Z) if w==z] for z in set(Z)]
    S["nontrivial_rank_conditioned"]+=any(rank(g)==1 for g in sub)
    assert all(rank(g)<=1 for g in sub)
print(json.dumps(dict(S),indent=2))
