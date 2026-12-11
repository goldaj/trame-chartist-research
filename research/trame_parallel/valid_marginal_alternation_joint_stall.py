"""Independent longest-subsequence DP and explanation by the trailing pair."""
import itertools,json
from collections import Counter
from research.trame_parallel.gram_marginal_alternation_joint_stall import clocks,event
def longest(w,kind):
    a=[1]*len(w)
    def ok(i,j):
        s=(i>=2)!=(j>=2);m=(i in (0,3))!=(j in (0,3))
        return s and m if kind==2 else s if kind==0 else m
    for i in range(len(w)):
        a[i]=1+max((a[j] for j in range(i) if ok(w[j],w[i])),default=0)
    return max(a)
def run():
    counts=Counter(); gap=Counter()
    for w in itertools.product(range(4),repeat=8):
        assert tuple(longest(w,i) for i in range(3))==clocks(w)[:3]
        n=0
        for k in range(4,9):
            old=clocks(w[:k-1])
            r=w[k-1];s=w[k-2];j=r%2
            if (r^s)==2 and old[3+j]<old[4-j]:
                n=k;gap[old[4-j]-old[3+j]]+=1;break
        assert n==event(w)[0]
        if n:counts["closing"]+=1
        if n and event(w,"both")[0]==n:counts["first_local_complement"]=counts["first_local_complement"]+1
        if n and clocks(w[:n])[3]==clocks(w[:n])[4]:counts["caught_up"]+=1
    print(json.dumps(dict(metrics=counts,trailing_gap_before=gap),sort_keys=True,indent=2))
if __name__=="__main__":run()
