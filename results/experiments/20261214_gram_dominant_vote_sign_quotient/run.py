from itertools import product,combinations
from collections import Counter
import json
def s(x):return (x>0)-(x<0)
def direct(w):
    votes=[s(y if abs(y)>abs(x) else -x) for x,y in combinations(w,2) if x*y<0 and abs(x)!=abs(y)]
    return sum(votes),len(votes)
def online(w,exclude=True):
    n=Counter();mag=Counter();v=k=0
    for x in w:
        u=s(x)
        if not u:continue
        d=n[-u]-(mag[(-u,abs(x))] if exclude else 0)
        v+=u*d;k+=d
        n[u]+=1;mag[(u,abs(x))]+=1
    return v,k
def main():
    c=Counter()
    for w in product(range(-2,3),repeat=6):
        a,b=direct(w);assert (a,b)==online(w)
        assert direct(w[::-1])==(-a,b)
        assert direct(tuple(10*x for x in w))==(a,b)
        x,y=online(w,False)
        c["words"]+=1;c["no_tie_filter_new_tuple"]+=(a,b)!=(x,y)
        c["no_tie_filter_new_sign"]+=s(a)!=s(x)
    w=(-2,2,-1)
    assert direct(w)==(-1,1) and online(w,False)==(0,2)
    print(json.dumps(dict(metrics=c,example=w,exact=direct(w),without_tie_filter=online(w,False)),indent=2))
if __name__=="__main__":main()
