from itertools import product
from collections import Counter
from functools import lru_cache
import json

def move(x,a):
    return min(4,max(0,x+a)) if a else x+(x<2)-(x>2)

@lru_cache(None)
def direct(w):
    Q={0,1,2,3,4}
    for a in w:Q={move(x,a) for x in Q}
    return frozenset(Q)

def run(w):
    nominal=(0,4);del_end=set();lo=hi=None
    N=W=S=0;revoked=False
    for i,a in enumerate(w,1):
        prev=nominal
        nominal=tuple(move(x,a) for x in nominal)
        del_end={tuple(move(x,a) for x in y) for y in del_end}|{prev}
        if i==1:lo,hi=prev
        else:lo,hi=min(move(lo,a),prev[0]),max(move(hi,a),prev[1])
        E={nominal}|del_end
        words={w[:i]}|{w[:j]+w[j+1:i] for j in range(i)}
        F={direct(x) for x in words}
        assert E=={(min(x),max(x)) for x in F}
        closed=nominal[0]==nominal[1]
        weak=all(u==v for u,v in E);strong=min(lo,nominal[0])==max(hi,nominal[1])
        assert strong==(len(set().union(*F))==1)
        if W:assert weak
        if S and not strong:revoked=True
        if closed and not N:N=i
        if weak and not W:W=i
        if strong and not S:S=i
    return N,W,S,revoked

def main():
    c=Counter();weaklag=Counter();stronglag=Counter();ex=None
    for w in product((-1,0,1),repeat=10):
        n,k,s,v=run(w)
        c["words"]+=1
        c["nominal"]+=bool(n);c["weak"]+=bool(k);c["strong"]+=bool(s)
        c["strong_not_persistent"]+=v
        c["weak_without_strong"]+=bool(k and not s)
        if k:weaklag[k-n]+=1
        if s:stronglag[s-n]+=1
        if n and n<10 and (not k or k>n+1):
            c["one_step_witness_overstates_weak"]+=1
            q=w[:n+1]
            if ex is None or len(q)<len(ex):ex=q
        if n and n<10 and (not s or s>n+1):c["one_step_witness_overstates_strong"]+=1
    print(json.dumps(dict(metrics=c,weak_lag=weaklag,strong_lag=stronglag,minimal_example=ex,minimal_example_run=run(ex)),indent=2))
if __name__=="__main__":main()
