from itertools import product, permutations
from collections import Counter
import json
L=(-2,-1,1,2)
K=3
def packet(a,start):
    n=len(a)
    k=(1<<n)-1
    alive={0}; signs=set()
    for m in range(k):
        if m not in alive:continue
        pos=start+sum(v for j,v in enumerate(a) if (m>>j)&1)
        for j,v in enumerate(a):
            if (m>>j)&1:continue
            u=pos+v
            if abs(u)>=K:signs.add(1 if u>0 else -1)
            else:alive.add(m|(1<<j))
    return signs,k in alive
from itertools import combinations_with_replacement
from math import factorial,prod
def greedy(a,s):
    A=list(a)
    for _ in range(len(A)):
        opt=[v for v in A if abs(s+v)<K]
        if not opt:return False
        q=min(opt,key=lambda v:(abs(s+v),v))
        A.remove(q);s+=q
    return True
def main():
    C=Counter();examples={}
    for a in combinations_with_replacement((-3,-2,-1,1,2,3),6):
        w=factorial(6)//prod(factorial(n) for n in Counter(a).values())
        for s in range(-2,3):
            sig,alive=packet(a,s)
            sides=({1} if s+sum(v for v in a if v>0)>=K else set())|({-1} if s+sum(v for v in a if v<0)<=-K else set())
            assert sig==sides
            net=s+sum(a)
            small=abs(net)<K and max(map(abs,a))<=2
            no=(abs(net)>=K or max(map(abs,a))>=2*K-1 or not any(abs(s+v)<K for v in a))
            cand=greedy(a,s) if not small and not no else False
            ok=small or cand
            assert not (no and alive) and not (ok and not alive) and not (no and ok)
            C["n"]+=w;C["multiset_cases"]+=1
            C["no_exit_witness_exact"]+=w*alive;C["guaranteed_exact"]+=w*(not alive)
            C["small_witness"]+=w*small;C["greedy_extra"]+=w*cand;C["guaranteed_simple"]+=w*no
            C["unknown"]+=w*(not no and not ok)
            C["unknown_alive"]+=w*(not no and not ok and alive)
            if not no and not ok:examples.setdefault("safe_exists" if alive else "unavoidable", (s,a))
    print(json.dumps(dict(metrics=C,examples=examples)))
if __name__=="__main__":main()
