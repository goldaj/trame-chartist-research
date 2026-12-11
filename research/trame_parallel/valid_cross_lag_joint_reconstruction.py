"""Cross-lag signature count monotonicity and two one-sided controls."""
import itertools,json
from collections import Counter
from research.trame_parallel.gram_cross_lag_joint_reconstruction import build,event,classes

def first(m,w,kind="either"):
    for n in range(4,len(w)+1):
        a,b,c,d=classes(m,w[:n])
        ok=(d==1 and a>1) if kind=="either" else d==1 and (b>1 if kind=="need_forward" else c>1)
        if ok:return n,a,b,c
    return 0,0,0,0

def run():
    m=build();summary=Counter();prevs=Counter();field=Counter()
    for w in itertools.product(range(4),repeat=8):
        v=[classes(m,w[:n]) for n in range(3,9)]
        assert all(all(a<=b for a,b in zip(u,z)) for u,z in zip(v,v[1:]))
        n,a,b,c=event(m,w,"instant")
        if not n:continue
        summary["both_needed"]+=1
        prev=v[n-4];assert prev[-1]==1
        if prev[0]==1:k="base_unique"
        elif min(prev[1:3])==1:k="one_needed"
        else:k="both_needed"
        prevs[k]+=1
        summary["either_equal"]+=first(m,w)[0]==n
        summary["forward_equal"]+=first(m,w,"need_forward")[0]==n
        summary["backward_equal"]+=first(m,w,"need_backward")[0]==n
        summary["equal_ablation_counts"]+=b==c
        field[a]+=1
    print(json.dumps(dict(metrics=summary,prior=prevs,base_ambiguity=field),sort_keys=True,indent=2))
if __name__=="__main__":run()
