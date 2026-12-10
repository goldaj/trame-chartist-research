"""Finite two-channel consistency certificate: both ambiguous, joint unique."""
from collections import Counter
from itertools import product
import json
BODY=(1,1,-1,-1)
WICK=(1,-1,1,1)
MATCH=(0,2,3,1)

def phases(x,motif):
    e=[0]*4
    for i,c in enumerate(x):
        if c:
            for j in range(4):e[j]+=int(c!=motif[(i+j)%4])
    return frozenset(i for i,v in enumerate(e) if v<=1)

def parse(b,w,match=MATCH):
    for k in range(1,len(b)+1):
        a=phases(b[:k],BODY);v=phases(w[:k],WICK)
        if min(len(a),len(v))<2:return None
        a1=[j for j in a if match[j] in v]
        if k>=3 and len(a1)==1:return (k,a1[0],len(a),len(v))
    return None

def main():
    typed=tuple(product((-1,1),repeat=6));hist=Counter();rival=Counter()
    examples={};collision=None;with_erase=0;disagree=0
    enc=lambda z:''.join({-1:"-",0:"0",1:"+"}[v] for v in z)
    for b,w in product(typed,repeat=2):
        a=parse(b,w);c=parse(b,w,(0,1,2,3))
        disagree+=bool(a)!=bool(c)
        hist[a[0] if a else 0]+=1;rival[c[0] if c else 0]+=1
        if a:
            k=a[0]
            assert parse(b[:k],w[:k])==a
            for u,v in product((-1,0,1),repeat=2):
                assert parse(b[:k]+(u,),w[:k]+(v,))==a
        z=b[:2]+(0,)+b[3:]
        with_erase+=parse(z,w) is not None
        # Compare actual first-boundary availability at fixed age (3).
        s1,s2=phases(b[:3],BODY),phases(w[:3],WICK)
        key=(b[:3].count(1),w[:3].count(1),len(s1),len(s2))
        if min(len(s1),len(s2))<2:continue
        d=examples.setdefault(key,{})
        d.setdefault(bool(a and a[0]==3),(enc(b[:3]),enc(w[:3]),sorted(s1),sorted(s2)))
        if collision is None and len(d)==2:collision={"marginals":key,"emits":d[True],"does_not_emit":d[False]}
    assert collision and sum(hist.values())==4096 and hist[0]<4096
    assert phases((1,1,0),BODY).issuperset(phases((1,1,-1),BODY))
    print(json.dumps({"pairs":4096,"closure_histogram_0_is_absent":dict(hist),"sham_histogram":dict(rival),
                     "different_emission_flags":disagree,"emits_body3_erased":with_erase,"collision":collision},indent=2,sort_keys=True))
if __name__=="__main__":main()
