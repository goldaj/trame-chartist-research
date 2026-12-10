"""Finite witness of non-synchronization after cold-starting loop erasure."""
from collections import Counter
from itertools import product
import json

ALPHABET=range(-2,3)

def step(s,x):
    if not x:
        return s,False
    a=tuple(z-x for z in s)
    if 0 in a:
        return a[:a.index(0)+1], True
    return a+(0,),False

def run(w,s=(0,)):
    out=False
    for x in w:
        s,out=step(s,x)
    return s,out

def audit(k):
    prefix=Counter(run(w)[0] for w in product(ALPHABET,repeat=8-k))
    tab=Counter()
    witness=None
    for w in product(ALPHABET,repeat=k):
        votes=Counter()
        cold=run(w)[1]
        for s,n in prefix.items():
            votes[run(w,s)[1]]+=n
        assert votes.total()==5**(8-k)
        tab["false_positive" if cold else "false_negative"]+=votes[not cold]
        tab["ambiguous"]+=bool(votes[True] and votes[False])
        tab["total"]+=votes.total()
        if witness is None and votes[True] and votes[False]:
            witness=[w,next(s for s in prefix if run(w,s)[1]),next(s for s in prefix if not run(w,s)[1])]
    return dict(tab, suffixes=5**k, prefix_states=len(prefix), witness=witness)

def absolute(w):
    s=[0]
    level=0
    out=False
    for x in w:
        level+=x
        out=bool(x and level in s)
        if out:s=s[:s.index(level)+1]
        elif x:s.append(level)
    return tuple(i-level for i in s),out

def main():
    for w in product(ALPHABET,repeat=6):
        assert run(w)==absolute(w)
        assert run(w)==run(w[3:],run(w[:3])[0])
    out={k:audit(k) for k in (2,4,6)}
    print(json.dumps(out,sort_keys=True,indent=2))

if __name__=="__main__":main()
