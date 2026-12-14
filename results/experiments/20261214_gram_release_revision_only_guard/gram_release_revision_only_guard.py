from itertools import product
from collections import Counter
import json
EVENTS=[('advance',x,r) for x,r in product((-1,0,1),(-1,1))]+[('revise',0,-1),('revise',0,1),('gap',0,0)]
def decode(E):
    I=N=0;truth=naive=None;ag=0
    for i,(tag,x,r) in enumerate(E,1):
        if tag=='gap':break
        N+=x+r
        if tag=='advance':
            ag+=1;I+=x
        if abs(I)>=2 and truth is None:truth=(ag,1 if I>0 else -1)
        if abs(N)>=2 and naive is None:naive=(i,1 if N>0 else -1)
    return truth,naive,I,N
def run():
    out=Counter();fixture=None
    for E in product(EVENTS,repeat=4):
        t,n,i0,n0=decode(E);out['words']+=1
        seen=[]
        for z in E:
            if z[0]=='gap':break
            seen.append(z)
        assert i0==sum(z[1] for z in seen) and n0-i0==sum(z[2] for z in seen)
        for j in range(len(E)+1):
            t2=decode(E[:j]+(('revise',0,1),)+E[j:])[0]
            assert t2==t
            out['stutter_checks']+=1
        out['gap']+=len(seen)<len(E)
        out['true_emit']+=t is not None
        out['naive_emit']+=n is not None
        out['naive_only']+=n is not None and t is None
        out['true_only']+=t is not None and n is None
        out['sign_inversion']+=t is not None and n is not None and t[1]!=n[1]
        if fixture is None and n and not t and all(q[0]!='gap' and q[1]==0 for q in E):fixture=E
    return dict(counts=out,fixture=fixture)
if __name__=='__main__':print(json.dumps(run(),indent=2))
