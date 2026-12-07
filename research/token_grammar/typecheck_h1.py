"""Private-data-free regression checks for causal grammar reuse."""
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import random
import sys

PROTOCOL="898cc6272759b0f2917c6483ad821f59a5b5d37f"
SEED=20261207

def type_of(path):
    level=swing=0
    for inc in path:
        level+=inc
        if abs(level)>abs(swing):
            swing=level
    return (swing>0)-(swing<0)

def surface(m): return m
def typed(m): return tuple(type_of(p) for p in m)
def bag(m): return tuple(sorted(typed(m)))

def paired(start,n,rng):
    for i in range(start,start+n):
        j,k=rng.randint(1,9),rng.randint(1,9)
        x=(100*i+j,-100*i+j,2)
        y=(-130*i-k,130*i-k,-3)
        yield ((x,y),True)
        yield ((y,x),False)

def lookup(rows,key):
    sums=defaultdict(Counter)
    for m,label in rows: sums[key(m)][label]+=1
    return {k:v[True]>v[False] for k,v in sums.items()}

def assess(train,ev,key):
    fit=lookup(train,key)
    good=Counter()
    for m,y in ev:
        good[y]+=fit.get(key(m),False)==y
    true=sum(y for _,y in ev); false=len(ev)-true
    return dict(ba=.5*(good[True]/true+good[False]/false),
                seen=sum(key(x) in fit for x,_ in ev),size=len(ev),rules=len(fit))

def open_at_origin(full):
    return "OPEN",full[0]

def bad_at_origin(full):
    return "CLOSED",full

def closure():
    a=("a","b"); b=("a","c")
    rows=[(a,True),(b,False)]*24
    x=assess(rows,rows,open_at_origin);y=assess(rows,rows,bad_at_origin)
    assert open_at_origin(a)==open_at_origin(b) and bad_at_origin(a)!=bad_at_origin(b)
    assert x["ba"]==.5 and y["ba"]==1
    return dict(paired_origins=len(rows),causal_snapshot=x,retroactive_wrong=y,
                causal_mutation_invariant=True,retroactive_detected=True)

def main(out):
    rng=random.Random(SEED)
    a=list(paired(1,24,rng)); b=list(paired(25,24,rng))
    assert {x for m,_ in a for x in m}.isdisjoint(x for m,_ in b for x in m)
    null_train=[(m,k) for m,_ in a for k in (False,True)]
    null_test=[(m,k) for m,_ in b for k in (False,True)]
    enc={"typed_order":typed,"surface":surface,"bag":bag}
    signal={k:assess(a,b,f) for k,f in enc.items()}
    null={k:assess(null_train,null_test,f) for k,f in enc.items()}
    assert [signal[k]["ba"] for k in enc]==[1.,.5,.5]
    assert all(v["ba"]==.5 for v in null.values())
    out.write_text(json.dumps(dict(protocol=PROTOCOL,seed=SEED,
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        ordered_signal=signal,null_signal=null,closure=closure(),market_fit=False),sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    main(Path(sys.argv[1]))
