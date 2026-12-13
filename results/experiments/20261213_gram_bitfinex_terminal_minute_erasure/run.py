from collections import defaultdict,Counter
from statistics import median
from decimal import Decimal as Q
from pathlib import Path
from itertools import product, permutations
from functools import lru_cache
import sys,json,hashlib
M=60000
def sg(v):return (v>0)-(v<0)
def valid(n,g,f):return sg(n) if g>0 and g>=f and 3*abs(n)>=2*g else 0
def group(v,n,g,f):
    N=len(v);full=(1<<N)-1
    @lru_cache(None)
    def walk(mask,a,b):
        if mask==full:return frozenset({0})
        o=set()
        for i,q in enumerate(v):
            if (mask>>i)&1:continue
            u=a+q;w=b+abs(q);s=valid(u,w,f)
            if s:o.add(s)
            else:o.update(walk(mask|(1<<i),u,w))
        return frozenset(o)
    return walk(0,n,g)
def seq(groups,f,compact=False):
    a=b=0
    for t,v in groups:
        for x,y in ([(sum(v),sum(map(abs,v)))] if compact else [(u,abs(u)) for u in v]):
            a+=x;b+=y;s=valid(a,b,f)
            if s:return (t,s)
    return None
def fast(v,a,b,f):
    net=sum(v);gross=sum(map(abs,v));end=valid(a+net,b+gross,f)
    if b+gross<f:return frozenset({0})
    if b+gross==f:return frozenset({end})
    if min(v)<0<max(v):return None
    d=sg(net)
    if b>=f:return frozenset({end})
    if end==-d:return frozenset({-d})
    if valid(a+d*(f-b),f,f)!=-d:return frozenset({end})
    return None

def possible(groups,f,accelerated=False):
    a=b=0;o=set();alive=True
    for t,v in groups:
        r=fast(v,a,b,f) if accelerated else None
        if r is None:
            if len(v)>10:return None
            r=group(v,a,b,f)
        o.update((t,s) for s in r if s)
        if 0 not in r:
            alive=False;break
        a+=sum(v);b+=sum(map(abs,v))
    if alive:o.add(None)
    return o
def fixtures():
    assert possible([(0,[-1,1])],1)=={(0,-1),(0,1)}
    assert possible([(0,[-1,1])],3)=={None}
    assert possible([(0,[-3,1])],2)=={(0,-1),None}
    for v in product((-2,-1,1,2),repeat=4):
        for f in (1,3,7):
            assert possible([(0,v)],f)=={seq([(0,w)],f) for w in set(permutations(v))}
def fast_fixtures():
    count=0;ok=0
    for v in product((-2,-1,1,2),repeat=4):
        for a,b in [(0,0),(0,3),(2,3),(-2,3)]:
            for f in (1,3,7):
                if valid(a,b,f):continue
                q=fast(v,a,b,f);count+=1
                if q is not None:
                    assert q==group(v,a,b,f)
                    ok+=1
    return count,ok
from datetime import datetime,timezone
def vote(xs,last=False):
    if len(xs)<3:return 0
    v=[s for _,s in xs if s]
    if not v:return 0
    return v[-1] if last else sg(sum(v))
assert vote([(0,1),(1,0),(2,-1),(3,-1)])==-1
assert vote([(0,1),(1,0),(2,-1)])==0
def run(cache,manifest):
    fixtures();fast_fixtures()
    u=Path(manifest).read_bytes()
    assert hashlib.sha256(u).hexdigest()=='62792c40af1912aa0d7dc3a3f7d5eed697dedaa502ecb08e49c03e132f4f3005'
    raw=json.loads(u);assert len(raw)==23
    total=Counter()
    for k,h in raw.items():
        b=(Path(cache)/(k+'.json')).read_bytes();assert hashlib.sha256(b).hexdigest()==h
        origin=int(datetime.strptime(k,'%Y%m%dT%H').replace(tzinfo=timezone.utc).timestamp())//60
        W=defaultdict(lambda:defaultdict(list));xs=[]
        for _id,t,q,_p in json.loads(b,parse_float=Q):
            assert origin-17<=t//M<origin-5
            W[t//M][t].append(Q(q))
        for m in range(origin-17+5,origin-5):
            past=[sum(abs(q) for v in W.get(i,{}).values() for q in v) for i in range(m-5,m)]
            if not all(past):continue
            f=median(past)/2;s=possible(sorted(W.get(m,{}).items()),f,True)
            total['eligible']+=1
            if s is None or len(s)!=1:
                total['indeterminate']+=1;continue
            a=next(iter(s));xs.append((m,a[1] if a else 0))
        v=vote(xs);l=vote(xs,last=True)
        a=[x for x in xs if x[0]!=origin-6];z=vote(a)
        total['eligible_slots_at_least_3']+=len(xs)>=3
        total['majority_slots']+=bool(v);total['no_last_slots']+=bool(z);total['last_sign_slots']+=bool(l)
        total['lost_no_last']+=bool(v and not z);total['new_no_last']+=bool(z and not v)
        total['opposite_no_last']+=bool(v and z and v!=z)
        total['opposite_last_sign']+=bool(v and l and v!=l)
        if len(a)!=len(xs):
            o=vote(xs[1:])
            total['removal_matched_slots']+=1
            total['removal_matched_change_terminal']+=v!=z
            total['removal_matched_change_initial']+=v!=o
            total['difference_both_erasures']+=z!=o
    print(json.dumps(dict(slots=len(raw),counts=dict(total)),indent=2))
if __name__=='__main__':run(*sys.argv[1:])
