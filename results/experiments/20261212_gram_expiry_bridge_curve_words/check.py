from itertools import product, pairwise
from collections import Counter
import json
from fractions import Fraction

def names(row):
    return sorted(k for k,v in row.items() if v>0)[:2]
def sign(x):return (x>0)-(x<0)
def record(a,b,bridge):
    if any(v<=0 for row in (a,b) for v in row.values()):return None
    if bridge:
        p=sorted(set(a)&b.keys())[:2]
        if len(p)<2:return None
        l,r=p
        return (l,r),sign(b[r]*a[l]-a[r]*b[l])
    p,q=names(a),names(b)
    if len(p)<2 or len(q)<2:return None
    l,r=p;u,v=q
    return (0,0),sign(b[v]*a[l]-a[r]*b[u])

def words(seq,bridge):
    last=None
    for i,(a,b) in enumerate(pairwise(seq),1):
        curr=record(a,b,bridge)
        if curr is None or curr[1]==0:last=None
        elif curr==last:
            yield i,curr
            last=None
        else:last=curr

def main():
    c=Counter();sample=None
    fix=[{1:1,2:2,3:2},{2:2,3:2,4:2}]
    assert record(*fix,True)==((2,3),0) and record(*fix,False)[1]==-1
    assert record({1:1},{2:2},True) is None and record({1:0,2:2},{1:1,2:2},True) is None
    for x in product((1,2,3),repeat=9):
        S=[dict(zip(k,x[3*j:3*j+3])) for j,k in enumerate(((1,2,3),(2,3,4),(2,3,4)))]
        a,b,d=S
        p,q=record(a,b,True)[1],record(a,b,False)[1]
        assert p==sign(Fraction(b[3],b[2])-Fraction(a[3],a[2]))
        assert p==record({k:v*2 for k,v in a.items()},{k:v*7 for k,v in b.items()},True)[1]
        v0,v1=map(bool,(list(words(S,True)),list(words(S,False))))
        c['different_letter']+=p!=q
        c['neutral_shared_not_nominal']+=p==0 and q!=0
        c['opposite_letters']+=p*q==-1
        c['bridge_closes']+=v0;c['nominal_closes']+=v1
        c['different_close']+=v0!=v1
        if not v0 and v1 and p==0:sample=sample or S
        for test in (False,True):
            assert list(words(S[:2],test))==[(i,s) for i,s in words(S,test) if i<2]
    assert sample is not None
    print(json.dumps(dict(metrics=c,counterexample=sample),sort_keys=True))
if __name__=="__main__":main()
