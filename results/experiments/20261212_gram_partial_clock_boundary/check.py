from itertools import permutations, product, pairwise
from functools import lru_cache
from collections import Counter
import json

IV=((0,0),(0,1),(1,1),(1,2),(2,2))
ORD=(0,1,0,1)
def constraints(xs):
    return [sum(1<<j for j,y in enumerate(xs) if i!=j and
               (y[2]<x[1] or (y[0]==x[0] and y[3]<x[3])))
            for i,x in enumerate(xs)]

def parse(xs, complete=True):
    if not complete:return 'open',None
    pred=constraints(xs)
    @lru_cache(None)
    def visit(mask,prev,signal):
        if mask==(1<<len(xs))-1:return frozenset((signal,))
        out=set()
        for i,x in enumerate(xs):
            if mask>>i&1 or pred[i]&~mask:continue
            confirmed=prev>=0 and xs[prev][0]!=x[0] and xs[prev][4]==x[4]
            out.update(visit(mask|1<<i,i,signal or (x[4] if confirmed else 0)))
        return frozenset(out)
    s=visit(0,-1,0)
    if not s:return 'invalid',None
    if len(s)>1:return 'ambiguous',s
    return ('none' if s=={0} else 'closed'),s

def reference(xs):
    # This constructor checks existence of a non-decreasing timestamp
    # assignment directly, not the predecessor bitset.
    possible=[]
    for p in permutations(range(len(xs))):
        now=-1; latest=[-1,-1]
        for j in p:
            s,a,b,k,_=xs[j]
            now=max(a,now)
            if now>b or k<=latest[s]:break
            latest[s]=k
        else:
            value=next((xs[i][4] for i,j in pairwise(p)
                         if xs[i][0]!=xs[j][0] and xs[i][4]==xs[j][4]),0)
            possible.append(value)
    return possible

def main():
    c=Counter();examples={}
    for rng in product(IV,repeat=4):
        for signs in product((-1,1),repeat=4):
            xs=tuple((s,a,b,i//2,signs[i]) for i,(s,(a,b)) in enumerate(zip(ORD,rng)))
            k,vs=parse(xs)
            rs=reference(xs)
            assert vs== (set(rs) if rs else None)
            assert parse(xs[::-1])==(k,vs)
            assert parse(xs,complete=False)==('open',None)
            c[k]+=1
            if rs:
                nominal=rs[0]
                c['nominal_closure']+=bool(nominal)
                if k=='ambiguous':
                    c['ambiguous_nominal_closure']+=bool(nominal)
                    if {-1,1}<=vs:
                        c['opposite_signs']+=1
                        examples.setdefault("opposite_signs",xs)
    assert c['closed'] and c['opposite_signs'] and c['ambiguous_nominal_closure'] and c['invalid']
    print(json.dumps({"counts":dict(c),"examples":examples},sort_keys=True))
if __name__=="__main__":
    main()
