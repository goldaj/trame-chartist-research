from itertools import product,combinations
from collections import Counter
import json
def token(a,b,x,y,L=None):
    return [(max(i,j),s) for i,j,s,r in zip(a,b,x,y) if s==r and (L is None or abs(i-j)<=L)]
def run():
    T=list(combinations(range(7),3));P=list(product((-1,1),repeat=3))
    out=Counter();fixture=None
    for a,b,x,y in product(T,T,P,P):
        N=token(a,b,x,y)
        G=token(a,b,x,y,1)
        assert G==[(t-10,s) for t,s in token(tuple(q+10 for q in a),tuple(q+10 for q in b),x,y,1)]
        out['cases']+=1
        out['matched_naive']+=len(N);out['matched_skew']+=len(G)
        out['false_positive_word']+=bool(N) and not G
        c=tuple(q+3 for q in b)
        H=token(a,c,x,y,1)
        assert len(N)==len(token(a,c,x,y))
        out['pause_changes_count']+=len(G)!=len(H)
        if fixture is None and G and not H:fixture=dict(first=a,second=b,shifted=c,votes_a=x,votes_b=y,certified=G)
    return dict(counts=out,fixture=fixture)
if __name__=='__main__':print(json.dumps(run(),indent=2))
