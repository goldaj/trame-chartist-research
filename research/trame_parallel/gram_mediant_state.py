"""Finite-state encoding of the exact rational-boundary preflight."""
from functools import lru_cache
from itertools import product
import json
from random import Random
from research.token_grammar.mediantsand_h1_963 import LETTER, parse

FRAC=tuple(sorted(set(LETTER.values())))
CHAR={k:1<<FRAC.index(v) for k,v in LETTER.items()}
CHOICE=((0,1),(1,3),(1,2),(2,2),(2,1),(3,1))

@lru_cache(maxsize=None)
def sides(a,b):
    rel=[f.numerator*(a+b)-f.denominator*a for f in FRAC]
    return (sum(1<<j for j,z in enumerate(rel) if z<0),sum(1<<j for j,z in enumerate(rel) if z>0))

def first(z):
    return (z&-z).bit_length()-1

def last(z):
    return z.bit_length()-1

def step(st,x):
    a,b,mask=st
    a+=x[0];b+=x[1]
    lo,hi=sides(a,b)
    lo&=mask;hi&=mask
    def equal(i,j):
        p,q=FRAC[i],FRAC[j]
        return a*(p.denominator+q.denominator)==(a+b)*(p.numerator+q.numerator)
    loc=bool(lo and hi and equal(last(lo),first(hi)))
    far=bool(lo and hi and equal(first(lo),last(hi)))
    return (a,b,mask|CHAR[x]),loc,far

def row(w,counts=None):
    st=(0,0,0)
    near=[];far=[]
    for i,x in enumerate(w,1):
        st,a,b=step(st,x)
        if a:near.append(i)
        if b:far.append(i)
        if counts is not None:counts[i-1].add(st)
    assert (near,far)==parse(w)
    return near,far

def main():
    seen=[set() for _ in range(6)]
    diff=aonly=bonly=0
    for w in product(CHOICE,repeat=6):
        a,b=row(w,seen)
        diff+=a!=b
        aonly+=bool(a) and not b
        bonly+=bool(b) and not a
    rng=Random(20261210)
    for _ in range(10000):row(rng.choices(tuple(LETTER),k=8))
    print(json.dumps(dict(words=6**6,different=diff,near_only=aonly,far_only=bonly,
        states=list(map(len,seen)),random_words=10000,letters=len(LETTER),fractions=len(FRAC)),
        sort_keys=True,indent=2))

if __name__=="__main__":main()
