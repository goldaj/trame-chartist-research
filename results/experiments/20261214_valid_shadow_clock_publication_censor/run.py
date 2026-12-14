from itertools import product,accumulate
from collections import Counter,defaultdict
import json

def hit(w):
    for i,x in enumerate(accumulate(w),1):
        if abs(x)>=2:return i,1 if x>0 else -1
    return (0,0)
def sg(x):return (x>0)-(x<0)
def order(a,b,d=2):return -1 if a+d<b else 1 if b+d<a else 0
def main():
    H=Counter(hit(w) for w in product((-1,0,1),repeat=6));stats=defaultdict(Counter)
    fixture=None
    for (a,x),na in H.items():
        for (b,y),nb in H.items():
            if not (a and b):continue
            n=na*nb
            K=order(a,b)!=0
            d0=sum(max(a+i,b+i)<=6 for i in range(3))*3
            d1=sum(max(a+i,b+j)<=6 for i in range(3) for j in range(3))
            assert d1==min(3,7-a)*min(3,7-b) and d0==3*min(3,7-max(a,b))
            if K and 0<d1<9 and fixture is None: fixture=[a,b,d1]
            for name,m in (("market_only",9),("common",d0),("independent",d1),("worst_case",9 if max(a,b)+2<=6 else 0)):
                z=stats[name]; amount=m*n
                z["visible"]+=amount;z["agreement"]+=amount*(x==y)
                z["lead_under_independent_delays"]+=amount*K
                z["max_nominal_hit_6"]+=amount*(max(a,b)==6)
    assert fixture
    print(json.dumps(dict(metrics=stats,fixture=fixture,denominator=9),indent=2))
if __name__=="__main__":main()
