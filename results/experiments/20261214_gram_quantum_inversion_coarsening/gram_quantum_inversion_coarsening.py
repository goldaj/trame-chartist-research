from itertools import combinations,product
from collections import Counter
import json
def s(x):return (x>0)-(x<0)
def emit(a,b,phase=None):
    if phase is None: conv=lambda t:t
    else: conv=lambda t:(t+phase)//2
    state=0
    for i,(x,y) in enumerate(zip(a,b)):
        u,v=conv(x),conv(y);d=s(v-u)
        if state*d<0:return i,max(u,v),d
        if d:state=d
def run():
    C=Counter();examples={};W=list(combinations(range(8),3))
    for a,b in product(W,repeat=2):
        f=emit(a,b);C['fine']+=bool(f)
        pp=[emit(a,b,k) for k in (0,1)]
        for k,r in enumerate(pp):
            if not r:continue
            i,t,d=r
            assert f and f[0]<=i and (f[1]+k)//2<=t
            C[f'phase{k}_cert']+=1
            if (f[1]+k)//2!=t:C[f'phase{k}_later']+=1
            if f[-1]!=d:
                C[f'phase{k}_reverse']+=1
                examples.setdefault('reverse',[a,b,f,k,r])
        if f and not any(pp):
            C['neither_phase']+=1
            examples.setdefault('both_lose',[a,b,f])
        if all(pp):
            C['both']+=1
            C['both_disagree']+=pp[0][-1]!=pp[1][-1]
    return dict(panels=len(W)**2,counts=C,examples=examples)
if __name__=='__main__':print(json.dumps(run(),indent=2))
