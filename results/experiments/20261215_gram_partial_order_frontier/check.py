from itertools import product
from collections import Counter,defaultdict
import json
AB=list(product((-1,0,1),repeat=2))
def motif(a,b):
    if a*b<=0 or abs(a+b)<3:return 0
    return 1 if a>0 else -1
def seq(a,b,x,y):
    last=motif(a+x,b+y)
    return motif(a+x,b) or last, motif(a,b+y) or last, last
def parse(word,rule):
    a=b=0
    for i,(x,y) in enumerate(word,1):
        p,q,r=seq(a,b,x,y)
        d={'AB':p,'BA':q,'END':r,'ROBUST':p if p==q else 0}[rule]
        if d:return i,d
        a+=x;b+=y
    return None
C=Counter()
aliases=defaultdict(set)
for w in product(AB,repeat=4):
    p,q,r,z=[parse(w,k) for k in ('AB','BA','END','ROBUST')]
    for name,value in zip(('ab','ba','end','robust'),(p,q,r,z)): C[name]+=bool(value)
    C['ab_ba_different']+=p!=q
    C['ab_ba_opposite']+=bool(p and q and p[1]!=q[1])
    C['robust_end_different']+=z!=r
    C['robust_end_both_different_cut']+=bool(z and r and z[0]!=r[0])
    C['robust_end_both_different_sign']+=bool(z and r and z[1]!=r[1])
    C['robust_end_equal_cut']+=bool(z and r and z[0]==r[0])
    assert z==parse(tuple((b,a) for a,b in w),'ROBUST')
    zr=parse(tuple((-a,-b) for a,b in w),'ROBUST')
    assert ((z[0],-z[1]) if z else None)==zr
    if z:
        i,s=z
        assert parse(w[:i],'ROBUST')==z
        for bucket in AB:
            assert parse(w[:i]+(bucket,)*(4-i),'ROBUST')==z
        aliases[tuple(map(sum,zip(*w)))].add((i,s))
C['terminal_classes_with_variable_cut_or_sign']=sum(len(s)>1 for s in aliases.values())
print(json.dumps(C,indent=2,sort_keys=True))
