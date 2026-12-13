from itertools import product
from collections import defaultdict
import json

def sky(P):
    h=l=None
    for t,b,a in P:
        x=b if h is None or b>h else None
        y=a if l is None or a<l else None
        if x is not None:h=x
        if y is not None:l=y
        if x is not None or y is not None:yield (t,x,y)

def query(P,h,b,u,v):
    for t,high,low in P:
        m=int(high is not None and high>=h*(4+u*t))|2*int(low is not None and low<=-b*(4+v*t))
        if m:return t,m
    return None,0

def transform(P,h,b,u,v):
    return [(t,high-h*u*t,low+b*v*t) for t,high,low in P]

def main():
    flat=[(0,12,12),(1,12,12),(2,12,12)]
    assert query(flat,4,4,-1,0)==(1,1)
    assert query(list(sky(flat)),4,4,-1,0)==(None,0)
    assert query(list(sky(transform(flat,4,4,-1,0))),4,4,0,0)==(1,1)
    out=defaultdict(lambda:defaultdict(int))
    for k in product((-12,-4,4,12),repeat=6):
        P=[(i,max(k[2*i:2*i+2]),min(k[2*i:2*i+2])) for i in range(3)]
        S=list(sky(P))
        for h,b,u,v in product(range(1,5),range(1,5),(-1,0,1),(-1,0,1)):
            tag="no_contraction" if min(u,v)>=0 else "at_least_one_contracts"
            row=out[tag]
            row["scenarios"]+=1;row["available_packets"]+=len(P)
            T=transform(P,h,b,u,v);U=list(sky(T))
            row["raw_kept"]+=len(S);row["corrected_kept"]+=len(U)
            X=query(P,h,b,u,v);Y=query(S,h,b,u,v);Z=query(U,h,b,0,0)
            assert X==Z
            if min(u,v)>=0:assert X==Y
            row["raw_errors"]+=int(X!=Y)
            row["raw_errors_same_boundary"]+=int(X!=Y and X[0]==Y[0])
            row["raw_missed_exits"]+=int(X[0] is not None and Y[0] is None)
            for i in (0,1):
                assert tuple(sky(T[:i+1]))==tuple(q for q in U if q[0]<=i)
    print(json.dumps({"by_group":out},indent=2))
if __name__=="__main__":main()
