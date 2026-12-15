from collections import defaultdict,deque
from itertools import product
import json

def pair(R,fifo):
    open_=deque();closed=[]
    for i,x in enumerate(R,1):
        if not x:continue
        if open_ and open_[0][1]!=x:
            j,s=open_.popleft() if fifo else open_.pop()
            closed.append((i,i-j,s))
        else:
            open_.append((i,x))
    return closed,open_
a=(-1,-1,1,1)
assert pair(a,True)[0]==[(3,2,-1),(4,2,-1)]
assert pair(a,False)[0]==[(3,1,-1),(4,3,-1)]
sets={k:defaultdict(set) for k in ("calendar","fifo","lifo","two_bags","both")}
rows=[]
for r in product((-1,0,1),repeat=9):
    F,O=pair(r,True);L,E=pair(r,False)
    C=tuple(i for i,d,s in F)
    assert C==tuple(i for i,d,s in L) and len(O)==len(E)
    for k in range(1,len(r)):
        for f,truth in [(True,F),(False,L)]:
            p,u=pair(r[:k],f)
            assert p==[v for v in truth if v[0]<=k]
    m=(sum(r),sum(map(abs,r)),len(O),C)
    fs=tuple((d,s) for i,d,s in F);ls=tuple((d,s) for i,d,s in L)
    words=dict(calendar=m,fifo=(m,fs),lifo=(m,ls),two_bags=(m,tuple(sorted(fs)),tuple(sorted(ls))),both=(m,fs,ls))
    X=[x for x in r if x];y=(int(X[-1]==X[-2]) if len(X)>=2 else -1)
    for k,w in words.items():sets[k][w].add(y)
    rows.append(words)
def good(k,row):return len(sets[k][row[k]])==1
res={k:dict(classes=len(v),certified=sum(good(k,r) for r in rows)) for k,v in sets.items()}
print(json.dumps(dict(n=len(rows),scores=res,
     fifo_unique=sum(good("fifo",r) and not good("lifo",r) for r in rows),
     lifo_unique=sum(good("lifo",r) and not good("fifo",r) for r in rows),
     joint_new=sum(good("both",r) and not (good("fifo",r) or good("lifo",r)) for r in rows)),indent=2))
