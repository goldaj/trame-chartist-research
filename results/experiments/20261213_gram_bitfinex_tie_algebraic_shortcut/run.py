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
def run(cache,manifest):
    fixtures();checks,nfast=fast_fixtures()
    u=Path(manifest).read_bytes()
    assert hashlib.sha256(u).hexdigest()=='62792c40af1912aa0d7dc3a3f7d5eed697dedaa502ecb08e49c03e132f4f3005'
    raw=json.loads(u);assert len(raw)==23
    total=Counter()
    for k,h in raw.items():
        b=(Path(cache)/(k+'.json')).read_bytes();assert hashlib.sha256(b).hexdigest()==h
        W=defaultdict(lambda:defaultdict(list))
        for _id,t,q,_p in json.loads(b,parse_float=Q):W[t//M][t].append(Q(q))
        total['tied_groups']+=sum(len(v)>1 for x in W.values() for v in x.values())
        total['mixed_groups']+=sum(min(v)<0<max(v) for x in W.values() for v in x.values())
        for m in range(min(W),max(W)+1):
            past=[sum(abs(q) for v in W.get(i,{}).values() for q in v) for i in range(m-5,m)]
            if not all(past):continue
            total['eligible']+=1
            r=sorted(W.get(m,{}).items());f=median(past)/2
            old=possible(r,f);s=possible(r,f,True)
            total["old_budget_stop"]+=old is None
            if old is not None:assert s==old
            if old is None and s is not None:total["newly_certified"]+=1
            if s is None:
                total['budget_stop']+=1;continue
            a=seq(r,f);c=seq(r,f,True)
            assert a in s
            total['compact_not_possible']+=c not in s
            total['seq_ne_compact']+=a!=c
            S={x for x in s if x is not None}
            if not S:total['no_passage']+=1
            elif None in s:total['optional']+=1
            elif len(S)==1:total['unique_observed_time_and_sign']+=1
            else:
                total['certain_nonunique']+=1
                total['sign_not_unique']+=len({x[1] for x in S})>1
                total['time_not_unique']+=len({x[0] for x in S})>1
    print(json.dumps(dict(slots=len(raw),fixtures=768,shortcut_fixtures=checks,shortcut_certified=nfast,counts=dict(total)),indent=2))
if __name__=='__main__':run(*sys.argv[1:])
