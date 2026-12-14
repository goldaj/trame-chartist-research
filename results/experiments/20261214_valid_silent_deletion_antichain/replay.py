from itertools import product
from collections import Counter
from functools import lru_cache
import json

def move(x,a):
    return min(4,max(0,x+a)) if a else x+(x<2)-(x>2)

def step(x,a):return tuple(move(z,a) for z in x)
def prune(S):
    return {s for s in S if not any(t!=s and t[0]<=s[0] and t[1]>=s[1] for t in S)}

def sig(n,S):
    U=S|{n}
    a=min(u for u,v in U);b=max(v for u,v in U)
    return all(u==v for u,v in U),a==b,(a,b)

def main():
    c=Counter();mx=Counter();events=Counter();states=set(); groups={}; ex=None
    for w in product((-1,0,1),repeat=10):
        n=(0,4);full=set();anti=set();E=F=[0,0];mi=ma=0
        for i,a in enumerate(w,1):
            prev=n;n=step(n,a)
            full={step(x,a) for x in full}|{prev}
            anti=prune({step(x,a) for x in anti}|{prev})
            g,h,z=sig(n,full)
            j,k,q=sig(n,anti)
            assert (g,h,z)==(j,k,q) and anti==prune(full)
            mi=max(mi,len(anti));ma=max(ma,len(full));states.add((n,tuple(sorted(anti))))
            key=(i,n,z)
            slot=groups.setdefault(key,{})
            slot.setdefault(g,(w[:i],tuple(sorted(anti))))
            if len(slot)>1 and (ex is None or i<ex[0][0]):ex=(key,slot[True],slot[False])
            E=[x or (i if v else 0) for x,v in zip(E,(g,h))]
            F=[x or (i if v else 0) for x,v in zip(F,(j,k))]
        assert E==F
        c["words"]+=1;mx[mi]+=1
        c["words_reduced_somewhere"]+=mi<ma
        events["weak"]+=bool(E[0]);events["strong"]+=bool(E[1])
    c["distinct_reduced_states"]=len(states)
    c["same_length_nominal_envelope_diff_weak"]=sum(len(g)>1 for g in groups.values())
    print(json.dumps(dict(metrics=c,max_retained=mx,events=events,minimal_collision=ex),indent=2))
if __name__=="__main__":main()
