from itertools import product
from collections import Counter

def vote(c,x,sym,strict):
    y=3-x
    def m(i,j):return c[i][j]+(c[j][i] if sym else 0)
    a,b,e=m(x,0),m(x,3),m(x,y)
    d,f,g=m(y,0),m(y,3),m(y,x)
    if strict and not (d+f+g):return 0
    if not e:return (b>a)-(b<a)
    if not (d+f+g) or not (a+b+d+f):return 0
    n=(b-a)*(d+f+g)+e*(f-d)
    return (n>0)-(n<0)

def f(w,strict):
    c=[[0]*4 for _ in range(4)]
    for i,x in enumerate(w[1:],1):
        a,b=(vote(c,x,q,strict) for q in (False,True))
        c[w[i-1]][x]+=1
        if i>=4 and x in (1,2) and a*b>0 and vote(c,x,False,strict)*vote(c,x,True,strict)<0:return i+1
    return 0
if __name__=="__main__":
    counts=Counter()
    for w in product(range(4),repeat=8):
        x,y=f(w,True),f(w,False)
        assert x==y
        counts[x]+=1
    assert counts=={0:64072,5:256,6:384,7:416,8:408}
    print(counts)
