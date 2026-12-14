from fractions import Fraction as F
from collections import Counter
from itertools import permutations,product
import json

def fit(x,y):
    if len(x)!=len(y) or len(set(x))<3:return None
    a=F(y[1]-y[0],x[1]-x[0]) if x[1]!=x[0] else None
    if a is None or a<=0:return None
    b=y[0]-a*x[0]
    return (a,b) if all(a*u+b==v for u,v in zip(x,y)) else None

def sign(x):return (x>0)-(x<0)
def run():
    assert fit([2,2,2],[5,5,5]) is None
    assert fit([1,2,3],[3,2,1]) is None
    assert fit([1,2,3],[3,5,7])==(2,1) and fit([1,2,3,4],[3,5,7,10]) is None
    c=Counter();fixture=None
    for x in permutations(range(-4,5),3):
        for a,b,v in product((1,2,3),range(-5,6),range(-5,6)):
            Y=tuple(a*u+b for u in x);V=a*v+b
            A,B=fit(x,Y);assert (A,B)==(a,b)
            c['affine']+=1
            g=sign(V-Y[-1]);r=sign((V-B)/A-x[-1]);naive=sign(V-x[-1])
            assert g==r==sign(v-x[-1])
            assert fit(x,(*Y[:2],Y[2]+1)) is None
            if naive!=g:
                c['naive_change']+=1
                c['naive_strict_flip']+=naive*g==-1
                if fixture is None and naive*g==-1:fixture=dict(old=x,new=Y,new_latest=V,naive=naive,genuine=g)
    return dict(counts=c,fixture=fixture)
if __name__=='__main__':print(json.dumps(run(),indent=2))
