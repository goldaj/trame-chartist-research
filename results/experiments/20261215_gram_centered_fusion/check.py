from itertools import product
from fractions import Fraction
from collections import defaultdict, Counter
import json

def token(w):
    return len(w),sum(x for x,y in w),sum(y for x,y in w),sum(x*y for x,y in w)
def fuse(a,b):
    return tuple(x+y for x,y in zip(a,b))
def cov(a):
    n,x,y,z=a
    return Fraction(z*n-x*y,n*n)

def main():
    H=defaultdict(Counter)
    examples={}
    N=0;trip=0
    for w in product(tuple(product((-1,1),repeat=2)),repeat=6):
        T=token(w);q=cov(T)
        for k in range(1,len(w)):
            a=token(w[:k]); b=token(w[k:])
            assert fuse(a,b)==T
            K=(k,T[1],T[2],cov(a),cov(b))
            H[K][q]+=1; N+=1
            if (K,q) not in examples:examples[K,q]=w
            for j in range(k+1,len(w)):
                b=token(w[k:j]);c=token(w[j:])
                assert fuse(fuse(a,b),c)==fuse(a,fuse(b,c))==T
                trip+=1
    keys=[k for k in H if len(H[k])>1]
    widest=max(keys,key=lambda k:max(H[k])-min(H[k]))
    cases=[(str(v),examples[widest,v]) for v in (min(H[widest]),max(H[widest]))]
    print(json.dumps(dict(pairs=N,triples=trip,weak_keys=len(H),ambiguous_keys=len(keys),
        ambiguous_pairs=sum(sum(H[k].values()) for k in keys),range0=str(max(H[widest])-min(H[widest])),
        key=[str(v) for v in widest],example=cases,full_collisions=0),indent=2))
if __name__=="__main__":main()
