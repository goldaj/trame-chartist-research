from itertools import product
from collections import Counter
import json,sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 6
assert N in (6,8)
def parse(x,mode,th=True):
    q=[]; n=0; last=None; t=0;active=0
    for j,k in enumerate(x,1):
        active+=bool(k)
        t+=1 if mode=='wall' else int(bool(k)) if mode=='event' else abs(k)
        d=(k>0)-(k<0); p=n+d
        if abs(p)>abs(n):q.append(t)
        elif abs(p)<abs(n):
            birth=q.pop()
            if last:
                a,b=last
                ds=t-birth,b-a
                if birth<b and (not th or max(ds)>=2*min(ds)):
                    return dict(bar=j,active=active,sign=1 if n>0 else -1,ratio=tuple(sorted(ds)))
            last=(birth,t) if q else None
        n=p
    return None

def t(a):return a['bar'] if a else None
def active(a):return (a['active'],a['sign'],a['ratio']) if a else None
C=Counter();witness={}
for x in product(range(-2,3),repeat=N):
    C['total']+=1
    m=[abs(v) for v in x if v]
    rev=iter(m[::-1])
    y=tuple((1 if v>0 else -1)*next(rev) if v else 0 for v in x)
    a,b,c,w=[parse(z,k) for k,z in [('wall',x),('event',x),('mass',x),('mass',y)]]
    q=parse(x,'event',False)
    assert t(q)==t(parse(x,'mass',False))==t(parse(x,'wall',False))
    for k,z in [('wall',a),('event',b),('mass',c),('reverse',w),('no_ratio',q)]:C[k]+=bool(z)
    for k,u,v in [('wall_event',a,b),('event_mass',b,c),('mass_reverse',c,w)]:
        C[k+'_date_diff']+=t(u)!=t(v)
        C[k+'_both']+=bool(u and v)
        C[k+'_both_date_diff']+=bool(u and v and t(u)!=t(v))
    for k,r in [('event',b),('mass',c)]:
        mir=parse(tuple(-v for v in x),k)
        assert mir==({**r,'sign':-r['sign']} if r else None)
        for i in (range(len(x)+1) if N==6 else (len(x)//2,)):
            assert active(parse(x[:i]+(0,)+x[i:],k))==active(r)
        if r:
            assert parse(x[:t(r)],k)==r
            assert parse(x[:t(r)]+(-2,)*(len(x)-t(r)),k)==r
    if t(c)!=t(w) and 'mass_order' not in witness:witness['mass_order']=[x,y,c,w]
    if b and c and t(b)!=t(c) and 'paired' not in witness:witness['paired']=[x,b,c]
print(json.dumps(dict(metrics=C,witness=witness),indent=2))
