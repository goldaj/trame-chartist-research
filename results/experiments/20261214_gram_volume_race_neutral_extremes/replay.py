from itertools import product
from collections import Counter
import json
def race(sign,v,budget):
    u=[0,0]
    for i,(z,x) in enumerate(zip(sign,v),1):
        if z:
            k=int(z>0);u[k]+=x
            if u[k]>=budget:return z*i
    return 0


def possible(w):
    s,v=zip(*w)
    return {race(q,v,3) for q in product(*[(z,) if z else (-1,0,1) for z in s])}

def check(w):
    s,v=zip(*w)
    a=tuple(z or -1 for z in s);b=tuple(z or 1 for z in s)
    lo,hi=race(a,v,3),race(b,v,3)
    nom=race(s,v,3)
    Q=possible(w)
    D={(z>0)-(z<0) for z in Q}
    x,y=(lo>0)-(lo<0),(hi>0)-(hi<0)
    assert (len(Q)==1)==(lo==hi)
    assert (len(D)==1)==(x==y)
    assert lo in Q and hi in Q and nom in Q
    if len(D)==1 and x:
        assert {min(map(abs,Q)),max(map(abs,Q))}=={abs(lo),abs(hi)}
    return nom,lo,hi,Q,D

def main():
    n=Counter();e={}
    for w in product(product((-1,0,1),(1,2)),repeat=6):
        for i in range(1,7):
            v,a,b,P,D=check(w[:i]);n["prefix_checks"]+=1
        n["words"]+=1
        n["nominal_close"]+=bool(v)
        n["certified_close_time_and_side"]+=len(P)==1 and 0 not in P
        n["certified_open"]+=P=={0}
        n["certified_side_only"]+=len(P)>1 and len(D)==1
        n["nominal_close_but_uncertain_side"]+=bool(v) and len(D)>1
        n["extremes_close_but_interior_open"]+=bool(a and b and 0 in P)
        n["both_sides_possible"]+=(-1 in D and 1 in D)
        if a and b and 0 in P:e.setdefault("missing_in_extremes",[w,a,b,sorted(P)])
    print(json.dumps(dict(metrics=n,examples=e),indent=2))
if __name__=="__main__":main()
