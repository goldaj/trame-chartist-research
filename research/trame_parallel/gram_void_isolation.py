from itertools import product
from collections import Counter
import json

STEPS=((1,0),(-1,0),(0,1),(0,-1))
DIAG=tuple(v for v in product((-1,0,1),repeat=2) if v!=(0,0))
def hole(seen,steps):
    lo=min(x for x,y in seen)-1; hi=max(x for x,y in seen)+1
    bot=min(y for x,y in seen)-1; top=max(y for x,y in seen)+1
    flood={(lo,bot)}
    todo=[(lo,bot)]
    while todo:
        x,y=todo.pop()
        for a,b in steps:
            p=x+a,y+b
            if lo<=p[0]<=hi and bot<=p[1]<=top and p not in seen and p not in flood:
                flood.add(p);todo.append(p)
    return (hi-lo+1)*(top-bot+1)>len(seen)+len(flood)

def cuts(word):
    x=y=0
    seen={(0,0)}; h4=h8=repeat=box=0
    for i,k in enumerate(word,1):
        a,b=STEPS[k]; x+=a;y+=b
        if not repeat and (x,y) in seen: repeat=i
        seen.add((x,y))
        if i<4:continue
        if not box and max(p[0] for p in seen)-min(p[0] for p in seen)>=2 and max(p[1] for p in seen)-min(p[1] for p in seen)>=2:box=i
        if not box:continue
        if not h4 and hole(seen,STEPS):h4=i
        if h4 and not h8 and hole(seen,DIAG):h8=i
    return h4,h8,repeat,box

def check():
    n=Counter(); times=Counter(); eg={}
    for w in product(range(4),repeat=8):
        a,d,r,b=cuts(w)
        n["words"]+=1
        if a:
            n["hole4"]+=1;times[a]+=1
            if not r or a<r:n["before_repeat"]+=1;eg.setdefault("before_repeat",w)
            if a!=b:n["not_box_boundary"]+=1
            if not d:n["diagonal_escape"]+=1;eg.setdefault("escape",w)
        if d:
            assert a and a<=d
            n["hole8"]+=1
    return dict(counts=dict(n),times=dict(times),examples=eg)
if __name__=="__main__":print(json.dumps(check(),sort_keys=True))
