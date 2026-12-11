"""Causally switch between a repeat-visit grammar and escape grammar."""
import itertools,json
from collections import Counter
from random import Random
A=(-2,-1,1,2)
def first_rule(before,last):
    if before is None or last is None:return 0
    return int(last[0]*before[1]>before[0]*last[1])
def parse(x,mode="dynamic",hist=(None,None),pick=None):
    if pick is None:pick=lambda:0
    before,last=hist
    out=[];begin=0;z=mass=0;memo={0}
    for i,b in enumerate(x,1):
        age=i-begin
        if age==1:
            if mode=="dynamic":rule=first_rule(before,last)
            elif mode=="last":rule=int(last is not None and 2*last[0]>=last[1])
            elif mode=="periodic":rule=len(out)%2
            elif mode=="iid":rule=pick()
            else:rule=int(mode=="revisit")
        z+=int(b);mass+=abs(int(b));hit=z in memo if rule else abs(z)>=3
        memo.add(z)
        if age>=2 and (hit or age==6):
            out.append((begin,i,rule,z,mass))
            before,last=last,(abs(z),mass)
            begin=i;z=mass=0;memo={0}
    return tuple(out)
def run():
    dif=Counter();presence=Counter()
    for x in itertools.product(A,repeat=8):
        d=parse(x);dd=tuple(z[1] for z in d)
        for t in range(9):assert tuple(z for z in d if z[1]<=t)==parse(x[:t])
        for mode in ("escape","revisit","last","periodic"):
            dif[mode]+=dd!=tuple(z[1] for z in parse(x,mode))
    rng=Random(5159);w=[rng.choice(A) for i in range(40000)]
    for z in parse(w)[128:]:presence[z[2]]+=1
    a=parse((1,-1,1,1,1),hist=((0,2),(1,2)))
    b=parse((1,-1,1,1,1),hist=((2,2),(1,2)))
    assert a[0][1]==2 and b[0][1]==5
    print(json.dumps(dict(different_boundaries=dif,warm_rule_counts=presence,fixture=[a,b]),sort_keys=True,indent=2))
if __name__=="__main__":run()
