import itertools,json
from functools import lru_cache
from research.trame_parallel.gram_ternary_median_consensus import roots

@lru_cache(None)
def collapse(w):
    if len(w)==1:return frozenset(w)
    return frozenset(a for i in range(len(w)-2)
        for a in collapse(w[:i]+(sorted(w[i:i+3])[1],)+w[i+3:]))

def run():
    n=diff=holes=0;ex=replacement=None;mismatch=0
    for w in itertools.product(range(4),repeat=7):
        a,b=collapse(w[:5]),collapse(w)
        assert a==roots(w[:5]) and b==roots(w)
        for k in (1,2,3):
            assert {(v>=k) for v in b}==collapse(tuple(int(v>=k) for v in w))
        if max(b)-min(b)+1>len(b):holes+=1
        if len(a)>1 and len(b)==1:
            if b<=a:
                n+=1
                if next(iter(b))!=sorted(w)[3]:
                    diff+=1
                    if ex is None:ex=dict(w=w,old=sorted(a),new=sorted(b),median=sorted(w)[3])
            else:
                mismatch+=1
                if replacement is None:replacement=dict(w=w,old=sorted(a),new=sorted(b))
    print(json.dumps(dict(consensus=n,consensus_not_global_median=diff,global_median_counterexample=ex,holes_in_reachable_roots=holes,replacement=mismatch,replacement_counterexample=replacement),indent=2))
if __name__=="__main__":run()
