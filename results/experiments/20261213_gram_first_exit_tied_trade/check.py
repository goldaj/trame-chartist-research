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
def outcomes(w):
    o=set();alive=True;start=0
    for i,a in enumerate(w):
        if not alive:break
        q,alive=packet(a,start)
        o.update((i,s) for s in q)
        start+=sum(a)
    return o|({None} if alive else set())
def simulate(w):
    s=0
    for i,a in enumerate(w):
        for v in a:
            s+=v
            if abs(s)>=K:return i,1 if s>0 else -1
    return None
def check():
    assert outcomes([(-2,2,2)])=={None,(0,1)}
    assert outcomes([(2,2,-2)])=={None,(0,1)}
    assert outcomes([(1,1,1)])=={(0,1)}
def main():
    check();C=Counter();examples={}
    for x in product(L,repeat=6):
        w=x[:3],x[3:]
        O=outcomes(w)
        P=set(simulate(v) for v in product(*(set(permutations(a)) for a in w)))
        assert O==P
        pre={None if s is None or s[0]>0 else s for s in O}
        assert pre==outcomes(w[:1])
        q=simulate([(sum(a),) for a in w])
        v={s for j,s in O-{None}}
        C["words"]+=1
        C["certain_exit"]+=None not in O
        C["certain_cause"]+=None not in O and len(v)==1
        C["certain_boundary_cause"]+=None not in O and len(O)==1
        C["optional_exit"]+=None in O and len(O)>1
        C["no_exit"]+=O=={None}
        C["both_causes"]+=len(v)==2
        C["net_misses_possible"]+=q is None and len(O-{None})>0
        C["net_misses_certain"]+=q is None and None not in O
        C["net_not_admissible"]+=q not in O
        for key,z in [("listed",w),("asc",[tuple(sorted(a)) for a in w]),("desc",[tuple(sorted(a,reverse=True)) for a in w])]:
            s=simulate(z);assert s in O
            C[key+"_asserts_on_optional"]+=None in O and s is not None
            C[key+"_misses_possible"]+=s is None and len(O-{None})>0
        if q is None and None not in O:examples.setdefault("certain_missed",x)
        if len(v)==2:examples.setdefault("both_causes",x)
        if q not in O:examples.setdefault("bad_net",x)
    print(json.dumps(dict(metrics=C,fixtures=examples)))
if __name__=="__main__":main()
