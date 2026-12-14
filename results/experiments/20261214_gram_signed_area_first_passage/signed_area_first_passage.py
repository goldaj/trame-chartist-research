from collections import Counter, defaultdict
from itertools import product
import json

STEPS=((1,0),(-1,0),(0,1),(0,-1))

def emit(word):
    x=y=s=clock=0
    hit=None
    for i in word:
        if i is None:
            continue
        dx,dy=STEPS[i]
        clock+=1
        s+=x*dy-y*dx
        x+=dx
        y+=dy
        if hit is None and abs(s)>=4:
            hit=(clock,1 if s>0 else -1)
    return hit,s

def bucket(word):
    axes=[i//2 for i in word]
    counts=Counter(word)
    return (len(word),*(counts[i] for i in range(4)),word[0],word[-1],
            sum(a!=b for a,b in zip(axes,axes[1:])))

def audit():
    a=(0,0,2,2)
    b=a[::-1]
    assert emit(a)==((4,1),4) and emit(b)==((4,-1),-4)
    assert emit(a+(1,3,1,3))[0]==emit(a)[0]
    assert emit((None,0,None,0,2,None,2))==emit(a)
    out={"paths":0,"emitted_paths":0,"unchanged_on_reversal":0}
    groups=defaultdict(Counter)
    prefix=set()
    for path in product(range(4),repeat=8):
        out["paths"]+=1
        first,area=emit(path)
        reverse,ar=emit(path[::-1])
        assert ar==-area
        out["unchanged_on_reversal"]+=int(first is not None and reverse==first)
        if first is None:continue
        n,k=first
        out["emitted_paths"]+=1
        assert emit(path[:n])[0]==first and emit(path[:n-1])[0] is None
        prefix.add(path[:n])
    for p in sorted(prefix):
        groups[bucket(p)][emit(p)[0][1]]+=1
    collisions=[c for c in groups.values() if len(c)==2]
    out.update(unique_emitted_prefixes=len(prefix),buckets=len(groups),
               mixed_buckets=len(collisions),prefixes_in_mixed_groups=sum(sum(c.values()) for c in collisions),
               minimal_disagreement_static_histogram=sum(min(c.values()) for c in collisions),
               by_event_count=dict(sorted(Counter(map(len,prefix)).items())))
    return out

if __name__=="__main__":
    print(json.dumps(audit(),indent=2))
