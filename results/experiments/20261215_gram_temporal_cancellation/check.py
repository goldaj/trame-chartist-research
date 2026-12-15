from itertools import product
from collections import Counter
import json
def parse(x,lifo):
    pending=[];sgn=0;emit=[]
    for t,b in enumerate(x,1):
        if not b:continue
        if not pending or sgn==b:
            pending.append(t);sgn=b
        else:
            i=pending.pop(-1 if lifo else 0)
            emit.append((t,t-i,b))
    return emit,pending
def dates(a):return [(t,d) for t,_,d in a]
out=Counter();examples={}
for x in product((-1,0,1),repeat=8):
    a,p=parse(x,True);b,q=parse(x,False)
    assert dates(a)==dates(b) and len(p)==len(q)==abs(sum(x))
    for k in range(len(x)):
        assert parse(x[:k],True)[0]==[z for z in a if z[0]<=k]
        assert parse(x[:k],False)[0]==[z for z in b if z[0]<=k]
    z='closed' if not p else 'open'
    out[z]+=1
    aa=tuple(j for _,j,_ in a);bb=tuple(j for _,j,_ in b)
    if not p:assert sum(aa)==sum(bb)
    if aa!=bb:out[z+'_order_diff']+=1
    if sum(aa)!=sum(bb):
        out[z+'_total_diff']+=1
        examples.setdefault(z+'_total_diff',(x,aa,bb))
    if max(aa,default=0)!=max(bb,default=0):
        out[z+'_max_diff']+=1
        examples.setdefault(z+'_max_diff',(x,aa,bb))
print(json.dumps(dict(words=3**8,counts=dict(out),examples=examples),indent=2))
