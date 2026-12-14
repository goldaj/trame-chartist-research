from itertools import product
from collections import Counter
import json

def s(x):return int(x>0)-int(x<0)
def direct(x,y):
    return {(s(a),s(b),s(b-a)) for a,b in product(x,y)}
def exact(a,b,c,d):
    knots=sorted({a,b,c,d,0}); pts={3*x for x in knots}
    pts|={x*2+y for x,y in zip(knots,knots[1:])}
    pts|={x+y*2 for x,y in zip(knots,knots[1:])}
    return direct([x for x in pts if a*3<=x<=b*3],[x for x in pts if c*3<=x<=d*3])

def main():
    out=Counter(); e=None; hist=Counter()
    for r,n,kr,kn in product(range(-8,9),range(-8,9),(0,3),(0,3)):
        a,b=r-kr,r+kr;c,d=n-kn,n+kn
        Q=exact(a,b,c,d)
        assert Q==direct(range(a*3,b*3+1),range(c*3,d*3+1))
        M=set(product(*map(set,zip(*Q))))
        assert Q<=M and Q
        out["boxes"]+=1;out["tuple_pruned_boxes"]+=M!=Q
        out["infeasible_marginal_tuples"]+=len(M-Q)
        out["feasible_joint_tuples"]+=len(Q)
        out["joint_singletons"]+=len(Q)==1
        out["marginal_singletons"]+=len(M)==1
        hist[len(Q)]+=1
        if M!=Q and e is None:e=dict(intervals=((a,b),(c,d)),impossible=sorted(M-Q),feasible=sorted(Q))
    print(json.dumps(dict(metrics=out,counts=hist,example=e),indent=2))
if __name__=="__main__":main()
