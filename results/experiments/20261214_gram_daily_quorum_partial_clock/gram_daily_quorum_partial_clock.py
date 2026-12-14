from itertools import product
from collections import defaultdict,Counter
import json
def vote(xs,q=3):
    return int(xs.count(1)>=q)-int(xs.count(-1)>=q)
def outcome(z):
    i=[k for k,x in enumerate(z) if x is None]
    P=set()
    for fill in product((-1,0,1),repeat=len(i)):
        y=list(z)
        for k,r in zip(i,fill):y[k]=r
        P.add(vote(y))
    return P
def run():
    U=defaultdict(Counter);examples={}
    for z in product((-1,0,1,None),repeat=4):
        k=z.count(None);c=U[k];O=outcome(z)
        observed=[x for x in z if x is not None]
        m=vote(observed,len(observed)//2+1);w=vote([x or 0 for x in z])
        q=vote(observed);certificate=O=={q} and q!=0
        assert bool(q)==certificate # 3 votes observed suffice and are necessary
        assert w in O
        c['cases']+=1
        c['possible_emission']+=bool(O-{0})
        c['conditional_sign_unique']+=len(O-{0})==1
        c['guaranteed_emission']+=0 not in O
        c['guaranteed_absence']+=O=={0}
        c['imputing_zero_misses_possible']+=not w and bool(O-{0})
        c['renorm_emits']+=bool(m)
        c['renorm_false_cert']+=bool(m) and O!={m}
        c['renorm_impossible']+=m not in O
        if m and m not in O:examples.setdefault('impossible',dict(word=z,renorm=m,compatible=sorted(O)))
        if k and m and O!={m} and 0 in O and m in O:examples.setdefault('uncertain',dict(word=z,renorm=m,compatible=sorted(O)))
    return dict(by_missing=U,examples=examples)
if __name__=='__main__':print(json.dumps(run(),indent=2))
