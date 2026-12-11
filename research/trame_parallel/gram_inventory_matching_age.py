"""First disagreement in the expiry of unmatched impulses under FIFO vs LIFO."""
from collections import Counter
from itertools import product
import json
def token(seq,ttl=3):
    queues=[[],[]]
    for i,x in enumerate(seq):
        if x is None:
            queues=[[],[]];continue
        expiry=[]
        for q,j in zip(queues,(0,-1)):
            e=[d for d in q if i-d[0]>=ttl]
            expiry.append(sum(s for _,s in e))
            q[:]=[d for d in q if i-d[0]<ttl]
            if x:
                if q and q[0][1]!=x:q.pop(j)
                else:q.append((i,x))
        if expiry[0]!=expiry[1]:return (i+1,*expiry)
    return (0,0,0)
def fixture():
    # The settlement at i=2 clears the newest under LIFO, exposing the oldest to expiry.
    a=(1,1,-1,0);b=(1,-1,1,0)
    assert Counter(a)==Counter(b) and token(a)==(4,0,1) and token(b)==(0,0,0)
    assert token(a[:3]+(None,0))==(0,0,0)
    assert token(a+(1,-1,0))==token(a)
    out={}
    for ttl in (2,3,4):
        count=0
        for seq in product((-1,0,1),repeat=8):
            k,f,l=token(seq,ttl)
            assert token([-x for x in seq],ttl)==(k,-f,-l)
            assert token(seq,9)==(0,0,0)
            if k:
                count+=1
                assert token(seq[:k],ttl)==(k,f,l)
        out[ttl]=count
    return dict(words=3**8,closure_count=out,order_matters=True,polarity_equivariance=True,missing_breaks_causality=True,no_expiry_no_event=True)
if __name__=="__main__":print(json.dumps(fixture(),sort_keys=True,indent=2))
