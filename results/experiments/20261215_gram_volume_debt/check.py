from collections import Counter
from itertools import product,groupby
import json
def parse(x,keep):
    out=[];v=0;lost=0
    for t,b in x:
        v+=b
        if v>=4:
            if keep:k,v=divmod(v,4)
            else:k=1;lost+=v-4;v=0
            out.append((t,k))
    return out,v,lost
def stamps(x):return list(enumerate(x,1))
def join(z):return [(t,sum(b for _,b in x)) for t,x in groupby(z,key=lambda p:p[0])]
c=Counter()
for x in product((0,1,3,7),repeat=8):
    z=stamps(x);a,r,l=parse(z,True);b,s,m=parse(z,False)
    assert l==0 and 4*sum(k for _,k in a)+r==sum(x)
    assert 4*sum(k for _,k in b)+s+m==sum(x)
    c['lost_words']+=bool(m);c['units_discarded']+=m;c['multi_date_words']+=any(k>1 for _,k in a)
    c['different_dates']+=list(t for t,_ in a)!=list(t for t,_ in b)
    for i,(t,w) in enumerate(z):
        assert parse(z[:i],True)[0]==[(v,k) for v,k in a if v<t]
        for j in range(1,w):
            z1=z[:i]+[(t,j),(t,w-j)]+z[i+1:]
            assert parse(join(z1),True)==(a,r,l) and parse(join(z1),False)==(b,s,m)
            c['same_date_splits']+=1
    d,_,_=parse(stamps(x[3:]+x[:3]),True)
    if len(d)==len(a):
        c['matched_rotation']+=1
        c['rotation_changed']+=list(t for t,_ in a)!=list(t for t,_ in d)
    if x[0]>1:
        y=(x[0]//2,x[0]-x[0]//2,*x[1:])
        c['cross_date_splits']+=1
        assert sum(k for _,k in parse(stamps(y),True)[0])==sum(k for _,k in a)
        c['reset_mass_changed']+=sum(k for _,k in parse(stamps(y),False)[0])!=sum(k for _,k in b)
assert parse(stamps([7,1]),False)[2]==3 and sum(k for _,k in parse(stamps([7,1]),True)[0])==2
assert len(parse(stamps([3,7,2]),False)[0])!=len(parse(stamps([3,3,4,2]),False)[0])
print(json.dumps(dict(words=4**8,counts=dict(c)),indent=2))
