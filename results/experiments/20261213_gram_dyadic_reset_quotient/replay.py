from fractions import Fraction as F
import json
from itertools import product

BREAKS=(-3,-2,0,2,3)
AMPS=(-2,-1,1,2)
SYMBOLS=list(product((1,2),AMPS))

def state(a):
    assert -3 < a < 3
    return next(i for i, cond in enumerate((a < -2,a == -2,-2 < a < 0,a == 0,0 < a < 2,a == 2,a > 2)) if cond)

def step(a,d,x):
    z=a/(2**d)+x
    if abs(z)>=3:
        return (1 if z>0 else -1), F(0)
    return 0,z

tab={}
pieces=0
for d,x in product(range(1,13),AMPS):
    crit=sorted(set(BREAKS)|{q for b in BREAKS if -3 < (q:=(b-x)*2**d) < 3})
    # Every singleton and open interval where input or transition label could change.
    reps=[F(i) for i in crit[1:-1]]+[F(a+b,2) for a,b in zip(crit,crit[1:])]
    check={}
    for a in reps:
        out,z=step(a,d,x)
        k=state(a);p=(out,state(z));pieces+=1
        assert k not in check or check[k]==p
        check[k]=p
    assert len(check)==7
    if d>2:assert all(tab[(k,2,x)]==v for k,v in check.items())
    else:tab.update({(k,d,x):v for k,v in check.items()})

reach={state(F(0))}
while True:
    expanded=reach|{tab[(k,*sym)][1] for k in reach for sym in SYMBOLS}
    if expanded==reach:break
    reach=expanded
part=dict.fromkeys(reach,0)
parts=[1]
while True:
    sigs={};new={}
    for k in sorted(reach):
        s=tuple((tab[(k,*sym)][0],part[tab[(k,*sym)][1]]) for sym in SYMBOLS)
        new[k]=sigs.setdefault(s,len(sigs))
    if len(set(new.values()))==len(set(part.values())):break
    part=new;parts.append(len(sigs))

counts=[0]*6
def rec(a,k,n):
    counts[n]+=1
    if n==5:return
    for d,x in product((1,2,3),AMPS):
        out,z=step(a,d,x)
        q,k1=tab[(k,min(d,2),x)]
        assert (q,k1)==(out,state(z))
        rec(z,k1,n+1)
rec(F(0),state(F(0)),0)
q=state(F(0))
for x in (-2,2):
    k=tab[(q,1,x)][1]
    assert tab[(k,1,x)][0]==x//2 and tab[(k,2,x)][0]==0
print(json.dumps({"cells_checked":pieces,"reachable":sorted(reach),"partition_sizes":parts,"words_by_length":counts,"tab":[[k,d,x,*v] for (k,d,x),v in sorted(tab.items())]},indent=2))
