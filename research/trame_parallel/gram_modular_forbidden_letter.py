from collections import Counter
from itertools import product

def predictions(w,p,intercept=True):
    out=set()
    for a,b,c in product(range(p),range(p),range(p) if intercept else (0,)):
        if all((a*w[i-1]+b*w[i-2]+c-w[i])%p==0 for i in range(2,len(w))):
            out.add((a*w[-1]+b*w[-2]+c)%p)
    return out

def cut(w,intercept=True):
    for n in range(5,len(w)+1):
        a,b=predictions(w[:n],2,intercept),predictions(w[:n],3,intercept)
        if a and b and not any(x%2 in a and x%3 in b for x in range(4)):
            assert len(a)==len(b)==1
            r=next(x for x in range(6) if x%2 in a and x%3 in b)
            return n,r
    return 0,0

def run():
    assert cut((2,0,1,0,0))==cut((2,0,1,0,0,3,2))==(5,5)
    a=Counter();c=Counter()
    for w in product(range(4),repeat=8):
        a[cut(w)[0]]+=1
        c[cut(w,False)[0]]+=1
    assert a=={0:56244,5:8192,6:960,7:128,8:12}
    assert c=={0:64588,5:832,6:112,7:4}
    return dict(front=dict(a),sans_intercept=dict(c))

if __name__=="__main__":
    print(run())
