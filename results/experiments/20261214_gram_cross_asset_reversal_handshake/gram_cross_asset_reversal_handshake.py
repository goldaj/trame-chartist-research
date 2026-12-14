from itertools import product
from collections import Counter
import json
def scan(seq):
    old=open_at=reply=0
    for t,x in enumerate(seq,1):
        if open_at and t-open_at>4:open_at=reply=0
        if not x:continue
        side=1 if x>0 else -1
        if abs(x)==2:
            if open_at:reply=side
        elif old*side<0:
            old=side;open_at=t;reply=0
        else:
            if open_at and reply==side:return t,side,open_at
            old=side
def oracle(w):
    A=[(i,x) for i,x in enumerate(w,1) if abs(x)==1]
    B=[(i,x//2) for i,x in enumerate(w,1) if abs(x)==2]
    candidates=[]
    for j in range(1,len(A)):
        a,s=A[j]
        if A[j-1][1]==s:continue
        for t,x in A[j+1:]:
            if t-a>4 or x!=s:break
            replies=[y for k,y in B if a<k<t]
            if replies and replies[-1]==s:
                candidates.append((t,s,a));break
    return min(candidates,default=None)
def run():
    C=Counter();mem={};event_alias=None
    for seq in product((0,-1,1,-2,2),repeat=7):
        o=oracle(seq)
        for t in range(8):
            x=seq[:t];assert scan(x)==oracle(x)==(o if o and o[0]<=t else None)
        C['cases']+=1;C['emits']+=o is not None
        A=[(i,x) for i,x in enumerate(seq) if abs(x)==1]
        B=[(i,x) for i,x in enumerate(seq) if abs(x)==2]
        witness=lambda T:(T[0],T[-1],len(T),sum(x for i,x in T)) if T else None
        k=(witness(A),witness(B))
        k0=mem.setdefault(k,(seq,o))
        if (k0[1] is None)!=(o is None) and event_alias is None:event_alias=[k0,[seq,o]]
    assert event_alias
    return dict(counts=C,prefixes=8*C['cases'],same_witness_different_event=event_alias)
if __name__=='__main__':print(json.dumps(run(),indent=2))
