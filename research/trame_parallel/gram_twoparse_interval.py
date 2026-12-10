"""Compress a positive reachability set to endpoints."""
from itertools import product
from collections import Counter
import json
import numpy as np
from research.token_grammar.twoparseopen_d1_866 import front

def advance(state,c):
    if state is None:return None
    l,u=state
    if c==0:l,u=l-1,u+1
    else:l,u=l+c,u+c
    l=max(1,l)
    return (l,u) if l<=u else None

def main():
    rng=np.random.default_rng(20261210)
    totals={}; witness=None
    for a in (np.array(list(product((-1,0,1),repeat=8))),rng.integers(-1,2,(1024,12))):
        b=front(a);c=Counter();seen={}
        for w,f in zip(a,b,strict=True):
            state=((0,0),(0,0));hist=[]
            for j,x in enumerate(w):
                state=advance(state[0],x),advance(state[1],-x)
                hist.append(state)
                for k,s in enumerate(state):
                    if s is None:
                        assert not f[j,k].any();c["empty"]+=1
                    else:
                        l,u=s
                        assert f[j,k].tolist()==[u-l+1,l,1];c["live"]+=1
                        if l==u:c["singleton"]+=1
            if any(x is not None for x in state):
                num=sum(all(x is not None for x in s) for s in hist)
                old=seen.setdefault(state,(w.tolist(),num))
                if old[1]!=num and witness is None:
                    witness={"last":state,"examples":[old,[w.tolist(),num]]}
        totals[len(a[0])]=dict(words=len(a),counts=c)
    print(json.dumps(dict(totals=totals,witness=witness),indent=2,sort_keys=True,default=int))
if __name__=="__main__":main()
