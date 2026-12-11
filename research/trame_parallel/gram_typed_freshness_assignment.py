"""Typed expiry when old obligations have equal dates but different source identity."""
import json
from itertools import product
def read(z,prio):
    queue=[]
    for i,cell in enumerate(z):
        expiry=[0,0]
        if cell is None:
            queue=[]
            yield tuple(expiry);continue
        for t,k,x in queue:
            if i>=t+2:expiry[k]+=x
        queue=[(t,k,x) for t,k,x in queue if i<t+2]
        yield tuple(expiry)
        if sum(cell)==0:continue
        for k in (0,1):
            x=cell[k]
            if not x:continue
            cand=[(t,(kind!=prio),idx) for idx,(t,kind,y) in enumerate(queue) if y==-x]
            if cand:queue.pop(min(cand)[2])
            else:queue.append((i,k,x))
def compare(z):
    for i,(l,r) in enumerate(zip(read(z,0),read(z,1),strict=True)):
        if l!=r:return i+1,l,r
    return 0,(0,0),(0,0)
def fixture():
    x=((1,1),(-1,0),(0,0))
    assert compare(x)==(3,(0,1),(1,0))
    assert compare(x[:2]+(None,))==(0,(0,0),(0,0))
    assert compare(x+((1,1),))==compare(x)
    f=dict(words=0,typed=0,untyped=0,single=0,duplicates=0)
    alphabet=list(product((-1,0,1),repeat=2))
    for z in product(alphabet,repeat=5):
        k,l,r=compare(z); f["words"]+=1
        f["typed"]+=k>0
        f["untyped"]+=any(sum(a)!=sum(b) for a,b in zip(read(z,0),read(z,1),strict=True))
        f["single"]+=bool(compare(tuple((a,0) for a,b in z))[0])
        f["duplicates"]+=bool(compare(tuple((a,a) for a,b in z))[0])
    assert f["untyped"]==f["single"]==0 and f["typed"]>0
    return f
if __name__=="__main__":print(json.dumps(fixture(),sort_keys=True,indent=2))
