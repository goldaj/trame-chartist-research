from itertools import product
from collections import Counter
import json
def race(sign,v,budget):
    u=[0,0]
    for i,(z,x) in enumerate(zip(sign,v),1):
        if z:
            k=int(z>0);u[k]+=x
            if u[k]>=budget:return z*i
    return 0


def tokens(w):
    s=[(x>0)-(x<0) for x in w];v=[abs(x) for x in w]
    return [race(s,v,b) for b in range(2,7)]
def sg(x):return (x>0)-(x<0)

def main():
    n=Counter(); ex=None; l=None
    for w in product((-2,-1,1,2),repeat=8):
        for m in range(1,9):
            V=tokens(w[:m]);a,b=V[0],V[-1];S={sg(x) for x in V}
            assert (len(set(V))==1)==(a==b)
            if a and b and sg(a)==sg(b) and len(S)>1:
                if ex is None or m<len(ex[0]):ex=(w[:m],V)
            n["prefix_checks"]+=1
        n["words"]+=1
        n["certified_joint"]+=a==b and a!=0
        n["certified_absence"]+=a==b==0
        n["both_endpoints_same_side"]+=bool(a and b and sg(a)==sg(b))
        n["endpoint_side_false_certificate"]+=bool(a and b and sg(a)==sg(b) and len(S)>1)
        n["ends_same_side_time_varies"]+=bool(a and b and sg(a)==sg(b) and a!=b)
        n["closed_low_open_high"]+=bool(a and not b)
        n["closed_high_open_low"]+=bool(b and not a)
    print(json.dumps(dict(metrics=n,shortest_opposite=ex),indent=2))
if __name__=="__main__":main()
