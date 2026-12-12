from itertools import product
from fractions import Fraction as F

def sgn(a):return (a>0)-(a<0)
def rot(x,y):
    return (3*x-4*y)*F(1,5),(4*x+3*y)*F(1,5)
def back(x,y):
    return (3*x+4*y)*F(1,5),(-4*x+3*y)*F(1,5)
def mean(a,b):return tuple(F(x+y,2) for x,y in zip(a,b))
def mask(a,b):
    return tuple(m if sgn(x)==sgn(y)==sgn(m) else F(0) for x,y,m in zip(a,b,mean(a,b)))
def gate(a,b):
    return mean(a,b) if sum(x*y for x,y in zip(a,b))>0 else (F(0),F(0))
def dec(w):return tuple(v>0 for v in [*w,*[-p for p in w]])
def run():
    words=list(product(range(-2,3),repeat=2))
    nw=nd=0
    example=None
    for a,b in product(words,repeat=2):
        u,v=rot(*a),rot(*b)
        assert back(*mean(u,v))==mean(a,b)
        assert back(*gate(u,v))==gate(a,b)
        w1,w2=mask(a,b),back(*mask(u,v))
        nw+=w1!=w2
        nd+=dec(w1)!=dec(w2)
        if example is None and dec(w1)!=dec(w2) and any(w1) and any(w2):
            example=a,b,w1,w2,dec(w1),dec(w2)
    print(len(words)**2,nw,nd,example)
if __name__=='__main__':run()
