"""Finite-state proof for the PHASECONSENSUS boundary, not the payload."""
from itertools import product
import json
from research.trame_parallel.gram_phaseconsensus import update,token

ZERO=(0,)*4
BIN=(-1,1)
TRI=(-1,0,1)

def step(s,x):
    n=update(s,x) if x else s
    v=min(n)
    return tuple(c-v for c in n)

def hit(s,t,k):
    return k>=4 and s.count(0)>1 and t.count(0)==1

def schedule(alpha):
    s={ZERO:()}
    tab=[]
    visited={}
    for age in range(50):
        key=(min(age,3),frozenset(s))
        if key in visited:return tab,visited[key],age
        visited[key]=age;tab.append(s)
        new={}
        for state,path in sorted(s.items()):
            for x in alpha:
                n=step(state,x)
                if not hit(state,n,age+1):
                    new.setdefault(n,path+(x,))
        s=new
    raise AssertionError("state sets did not repeat")

def probe(s,x,age):
    for k,i in enumerate(x,age+1):
        t=step(s,i)
        if hit(s,t,k):return k
        s=t
    return None

def report():
    table,a,b=schedule(BIN)
    assert (a,b)==(6,7)
    suffix={}
    for k in range(5,b+5):
        d={}
        for x in product(BIN,repeat=5):
            q={p==k for s in table[k-5] if (p:=probe(s,x,k-5)) is None or p==k}
            if q:d[''.join('+' if v==1 else '-' for v in x)]=sorted(q)
        suffix[k]=d
    assert {k:sum(len(v)==2 for v in d.values()) for k,d in suffix.items()}=={5:0,6:2,7:0,8:0,9:0,10:0,11:0}
    steady={}
    for k,d in suffix.items():
        if k<7:continue
        for x,(v,) in d.items():
            assert steady.setdefault(x,v)==v
    for n in range(7,15):
        for x in product(BIN,repeat=n):
            d=token(x)
            if d and d["length"]<n:continue
            k=''.join('+' if v==1 else '-' for v in x[-5:])
            assert steady[k]==bool(d)
    states,u,v=schedule(TRI)
    assert (u,v)==(6,7)
    case=None
    for s,p in sorted(states[u].items()):
        for t,q in sorted(states[u].items()):
            for x in BIN:
                if hit(s,step(s,x),u+1) and not hit(t,step(t,x),u+1):
                    case=(p,q,x);break
            if case:break
        if case:break
    assert case
    p,q,x=case
    for k in (0,1,8,32,128):
        assert probe(ZERO,p+(0,)*k+(x,),0)==len(p)+k+1
        assert probe(ZERO,q+(0,)*k+(x,),0) is None
    enc=lambda z:''.join({-1:"-",0:"0",1:"+"}[v] for v in z)
    print(json.dumps({"binary_surviving_state_counts":[len(s) for s in table],"binary_fixed_point":a,
                      "minimum_length_for_5_sign_rule_checked":7,"binary_tardy_suffix_decisions":steady,
                      "length6_conflicts":[s for s,v in suffix[6].items() if len(v)==2],
                      "ternary_surviving_state_counts":[len(s) for s in states],"ternary_fixed_point":u,
                      "ternary_collision_prefixes":[enc(p),enc(q)],"shared_last_sign":enc([x])},indent=2,sort_keys=True))
if __name__=="__main__":report()
