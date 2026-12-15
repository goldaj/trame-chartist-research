from itertools import product,accumulate
from fractions import Fraction
from collections import defaultdict,Counter
import json

def word(w):
    n=sum(map(abs,w)) or 1;c=list(accumulate(w))
    rank=sum(((c[-1]>x)-(c[-1]<x)) for x in c[:-1])
    return tuple([Fraction(sum(w[start:start+2]),n) for start in range(0,len(w),2)]+[Fraction(rank,5)])
def neg(w):return tuple(-x for x in w)
def norm(w,token):
    v=neg(token);ref=v<token
    return (v,neg(w)) if ref else (token,w)
def sign(x):return (x>0)-(x<0)
W=list(product((-1,0,1),repeat=6));A=defaultdict(set);B=defaultdict(set);C=defaultdict(set)
for w in W:
    v=word(w)
    assert word(neg(w))==neg(v)
    assert v==word(tuple(x*7 for x in w))
    A[v].add(w)
    key,rep=norm(w,v)
    assert key==norm(neg(w),word(neg(w)))[0]
    B[key].add(rep)
    raw=v+(Fraction(w[-1]),)
    k,r=norm(w,raw);C[k].add(r)
def stats(bank,quotient):
    O=Counter()
    for k,W in bank.items():
        w={min(v,neg(v)) for v in W} if quotient else W
        O["classes"]+=1
        O["colliding_classes"]+=len(w)>1
        O["paths_in_collisions"]+=len(w) if len(w)>1 else 0
        # A self-mirror word has no sign orientation; do not score unidentifiable orientation.
        if quotient and k==neg(k):
            O["self_mirror_classes"]+=1
            O["self_mirror_paths"]+=len(w);continue
        targets=[{sign(v[-1]) for v in W},
                 {next((sign(x) for x in reversed(v) if x),0) for v in W}]
        for i,k0 in enumerate(["last_sign","last_nonzero_sign"]):
            if len(targets[i])>1:
                O[k0+"_classes"]+=1;O[k0+"_paths"]+=len(w)
    return dict(O)
out=dict(n=len(W),n_mirror_orbits=len({min(w,neg(w)) for w in W}),
         raw=stats(A,False),mirror=stats(B,True),mirror_with_last=stats(C,True))
assert stats(C,True).get("last_sign_classes",0)==0
print(json.dumps(out,indent=2))
