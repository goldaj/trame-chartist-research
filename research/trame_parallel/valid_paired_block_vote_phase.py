"""Independent tests for tied pairs, reflection, and different window anchors."""
import itertools,json
from collections import Counter
from research.trame_parallel.gram_paired_block_vote_phase import STEP,event,sign,votes
def measure(w,mode):
    n=len(w)
    def score(i):
        u,v=w[i],w[i+1]
        z=sign(u+v)
        if z or mode=="neutral":return z
        return sign(u if mode=="first" else v)
    a=2*sum(score(i) for i in range(0,n,2))
    b=2*sum(score(i) for i in range(1,n-1,2))+sign(w[0])+sign(w[-1])
    return a,b
def find(w,mode):
    prev=False
    for i in (4,6,8):
        a,b=measure(w[:i],mode)
        if i>=6 and prev and a*b<0:return i
        prev=a*b>0
    return 0
def run():
    counts=Counter();before=Counter()
    for w in itertools.product(STEP,repeat=8):
        n=event(w)[0];assert n==find(w,"neutral")
        nr=event(w[::-1])[0]
        if n!=nr:counts["reverse_window_diff"]+=1
        assert n==event(tuple(-a for a in w))[0]
        for k in (4,6,8):
            assert votes(w[:k])==votes(w[:k][::-1])
        if n:
            counts["neutral"]+=1
            q,r=find(w,"first"),find(w,"last")
            counts["same_first"]+=q==n
            counts["same_last"]+=r==n
            counts["same_both"]+=q==r==n
            counts["no_tied_pair"]+=all(a+b!=0 for a,b in zip(w[:n],w[1:n]))
            before[measure(w[:n-2],"neutral")]+=1
    print(json.dumps(dict(metrics=counts,preceding_vote_types=len(before)),sort_keys=True,indent=2))
if __name__=="__main__":run()
