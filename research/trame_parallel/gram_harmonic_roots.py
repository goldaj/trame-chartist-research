"""Causal word boundary: concurrent polynomial cancellation on two rhythms."""
from itertools import product
from collections import Counter
import json

def first(word):
    total=time=alternating=0;out=[0,0,0,0];active=0
    for i,c in enumerate(word):
        active+=int(c!=0)
        total+=c;time+=i*c
        alternating+=(-1)**i*c
        if active<4 or c==0 or total:continue
        for j,accept in enumerate((True,time==0,alternating==0,time==0 and alternating==0)):
            if accept and not out[j]:
                out[j]=i+1
    return tuple(out)

def div(word):
    a=list(word)
    g=[1,-1,-1,1]
    for j in range(len(a)-1,2,-1):
        q=a[j]
        for k,r in enumerate(g):
            a[j-3+k]-=q*r
    return not any(a)

def audit():
    c=Counter();examples={}
    for x in product((-1,0,1),repeat=9):
        a,b,d,j=first(x)
        assert tuple(first(-v for v in x))==(a,b,d,j)
        if j:
            assert div(x[:j]) and first(x[:j])==(a,b,d,j) and first(x[:j-1])[-1]==0
        for i,k in enumerate((a,b,d,j)):
            c[f"arm_{i}_closures"]+=k>0
        if b and not j:
            c["moment_not_joint"]+=1;examples.setdefault("moment_not_joint",x[:b])
        if d and not j:
            c["alternate_not_joint"]+=1;examples.setdefault("alternate_not_joint",x[:d])
        if j and j!=a:
            c["different_joint_vs_balance"]+=1;examples.setdefault("different_joint_vs_balance",x[:j])
    assert len(examples)==3
    return dict(words=3**9,counts=c,fixtures=examples)

if __name__=="__main__":
    print(json.dumps(audit(),sort_keys=True,indent=2))
