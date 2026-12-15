from itertools import product,accumulate
from collections import Counter,defaultdict,deque
import json
def parse(x,older,ratio=True,spacing=1):
    q=deque()
    p=0; last=None
    for j,d in enumerate(x,1):
        i=j*spacing
        n=p+d
        if abs(n)>abs(p):q.append(i)
        elif abs(n)<abs(p):
            k=q.popleft() if older else q.pop()
            if last:
                a,b=last
                u,v=i-k,b-a
                if k<b and (not ratio or max(u,v)>=2*min(u,v)):
                    return (j, 1 if p>0 else -1,tuple(sorted((u//spacing,v//spacing))))
            last=(k,i) if q else None
        p=n;assert abs(p)==len(q)
    return None

metrics=Counter()
aliases=defaultdict(set)
witness={}
for x in product((-1,0,1),repeat=8):
    metrics['total']+=1
    old,new=parse(x,True),parse(x,False)
    oc,nc=parse(x,True,False),parse(x,False,False)
    def date(z):return z[0] if z else None
    metrics['fifo']+=bool(old);metrics['lifo']+=bool(new)
    metrics['fifo_no_ratio']+=bool(oc);metrics['lifo_no_ratio']+=bool(nc)
    metrics['date_diff']+=date(old)!=date(new)
    metrics['date_diff_no_ratio']+=date(oc)!=date(nc)
    metrics['both_ratio']+=bool(old and new)
    metrics['both_ratio_date_diff']+=bool(old and new and old[0]!=new[0])
    metrics['same_date_diff_shape']+=bool(old and new and old[0]==new[0] and old[2]!=new[2])
    if old and new and old[0]!=new[0] and 'both' not in witness:witness['both']=[x,old,new]
    if bool(old)!=bool(new) and 'single' not in witness:witness['single']=[x,old,new]
    key=(sum(v==0 for v in x),sum(x),abs(sum(x)),max(map(abs,accumulate(x))))
    aliases[key].add(date(old))
    for k,z in [(True,old),(False,new)]:
        inv=parse(tuple(-v for v in x),k)
        assert inv==((z[0],-z[1],z[2]) if z else None)
        assert parse(x,k,spacing=2)==z
        if z:
            assert parse(x[:z[0]],k)==z
            assert parse(x[:z[0]]+(1,)*(len(x)-z[0]),k)==z
            assert parse(x[:z[0]]+(-1,)*(len(x)-z[0]),k)==z
metrics['weak_control_classes']=len(aliases)
metrics['weak_control_aliases']=sum(len(s)>1 for s in aliases.values())
print(json.dumps(dict(metrics=metrics,examples=witness),indent=2))
