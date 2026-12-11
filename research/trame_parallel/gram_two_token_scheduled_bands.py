"""Stopping boundaries chosen at token birth by two already-closed tokens."""
import itertools,json
from collections import Counter
from random import Random
STEP=(-2,-1,1,2)
BANDS=((3,3),(2,4),(4,2),(4,4))
def choose(prev,last):
    if prev==last==1:return 1
    if prev==last==-1:return 2
    if prev==0 or last==0:return 3
    return 0
def stream(w,mode="dynamic",history=(0,0),offset=0):
    p,q=history; start=0; bal=0; out=[]; l,u=BANDS[3]
    for i,x in enumerate(w):
        age=i-start+1
        if age==1:
            rule=choose(p,q) if mode=="dynamic" else 0 if mode=="static" else (len(out)+offset)%4
            l,u=BANDS[rule]
        bal+=x
        if age>=2 and (bal<=-l or bal>=u or age==6):
            sign=(bal>0)-(bal<0)
            out.append((start,i+1,rule,bal,sign))
            p,q=q,sign
            start=i+1;bal=0
    return tuple(out)
def run():
    closes={k:Counter() for k in ("dynamic","static","periodic")};delta=Counter();rules=Counter();inside=0
    for w in itertools.product(STEP,repeat=8):
        x={k:stream(w,k) for k in closes}
        b={k:tuple(v[1] for v in x[k]) for k in x}
        for k in closes:closes[k].update(b[k])
        delta["dynamic_vs_static"]+=b["dynamic"]!=b["static"]
        delta["dynamic_vs_periodic"]+=b["dynamic"]!=b["periodic"]
        for z in x["dynamic"]:rules[z[2]]+=1
        for n in range(9):assert tuple(z for z in x["dynamic"] if z[1]<=n)==stream(w[:n])
        inside+=len(x["dynamic"])>=3
    a=stream((-1,-1,1,1),history=(1,1))
    b=stream((-1,-1,1,1),history=(-1,1))
    assert a[0][1]==2 and not b
    rng=Random(4719); x=[rng.choice(STEP) for _ in range(40000)]
    warm=stream(x); stats=Counter(z[2] for z in warm[128:])
    cold=87600/sum(rules.values())
    print(json.dumps(dict(warmup_tokens_removed=128,warm_rule_counts=stats,cold_wide_share=cold,closures=closes,different_boundaries=delta,rules=rules,three_completed=inside,memory_fixture=dict(same=a,opposite=b)),sort_keys=True,indent=2))
if __name__=="__main__":run()
