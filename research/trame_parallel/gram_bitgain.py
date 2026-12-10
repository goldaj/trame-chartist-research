"""Closing punctuation as evidence for contextual coding rather than sign imbalance."""
from fractions import Fraction
from itertools import product
from collections import Counter
import json

def scan(seq,cap=4):
    n=[1,1];m=[[1,1],[1,1]]
    last=-1;P=Q=Fraction(1);hit=None
    for i,x in enumerate(seq,1):
        if x==0:continue
        j=int(x>0)
        P*=Fraction(n[j],sum(n))
        n[j]+=1
        if last<0:Q*=Fraction(1,2)
        else:
            Q*=Fraction(m[last][j],sum(m[last]))
            m[last][j]+=1
        last=j
        if hit is None and sum(n)>=6 and Q>=cap*P:
            hit=(i,str(Q/P),sum(t[0]+t[1]-2 for t in m),x)
    return hit,P,Q

def run():
    exact=Fraction(0);alt=Fraction(0);mass=Fraction(0);hist=Counter()
    witness=None;seen={}
    for s in product((-1,1),repeat=12):
        c,p,q=scan(s)
        exact+=p;alt+=q
        r,_,_=scan(tuple(-x for x in s))
        assert bool(c)==bool(r)
        if c:
            hist[c[0]]+=1;mass+=p
            assert c[:3]==r[:3] and c[3]==-r[3]
            for a in (-1,0,1):
                assert scan(s[:c[0]]+(a,))[0]==c
        key=(s.count(1),s[-1])
        d=seen.setdefault(key,{})
        d.setdefault(bool(c),(s,c))
        if witness is None and len(d)==2:
            enc=lambda x:''.join("+" if v==1 else "-" for v in x)
            witness={"cut_sequence":enc(d[True][0]),"no_cut_sequence":enc(d[False][0]),"emission":d[True][1],"common_key":key}
    assert exact==alt==1 and 0<mass<=Fraction(1,4) and witness
    c=scan((1,-1)*6)[0]
    assert c and scan((0,0)+(1,-1)*6)[0][0]==c[0]+2
    print(json.dumps({"enumerated":4096,"closed":sum(hist.values()),"closures":dict(hist),
                      "prob_null_beta":float(mass),"prob_null_uniform":sum(hist.values())/4096,
                      "null_mass_exact":str(exact),"context_mass_exact":str(alt),"witness":witness},indent=2,sort_keys=True))
if __name__=="__main__":run()
