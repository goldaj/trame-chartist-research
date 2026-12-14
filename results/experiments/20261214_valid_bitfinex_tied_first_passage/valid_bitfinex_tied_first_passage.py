from collections import defaultdict,Counter
from decimal import Decimal as D
from zipfile import ZipFile
from hashlib import sha256
from functools import lru_cache
import sys,json
def sign(x):
    return int(x>=1)-int(x<=-1)
def batch(s,W):
    l=s+sum(x for x in W if x<0)
    h=s+sum(x for x in W if x>0)
    end=s+sum(W)
    if l>-1 and h<1:return {0},'safe'
    if all(x>0 for x in W) or all(x<0 for x in W):return {sign(end)},'pure'
    if len(W)>8:return ({-1} if l<=-1 else set())|({1} if h>=1 else set())|({0} if not sign(end) else set()),'bounded'
    @lru_cache(None)
    def f(i,v):
        if sign(v):return frozenset([sign(v)])
        if not i:return frozenset([0])
        return frozenset().union(*(f(i^(1<<j),v+w) for j,w in enumerate(W) if i>>j&1))
    try:return set(f((1<<len(W))-1,s)),'dp'
    finally:f.cache_clear()
def run(fn):
    groups=defaultdict(Counter)
    with ZipFile(fn) as z:
        ns=set(z.namelist());m=json.loads(z.read('manifest.json'));assert len(m)==414
        for k,r in m.items():
            f='windows/'+k+'.json'
            if f not in ns:continue
            raw=z.read(f);assert r['valid'] and r['sha256']==sha256(raw).hexdigest()
            T=defaultdict(list)
            for _,t,v,_ in json.loads(raw,parse_float=D):T[t].append(D(v))
            bs=D(0);first=None;live=True;P=set();ex=Counter()
            for t,W in sorted(T.items()):
                if live:
                    R,kind=batch(bs,W);ex[kind]+=1
                    P.update((t,x) for x in R if x)
                    live=0 in R
                bs+=sum(W)
                if first is None and sign(bs):first=(t,sign(bs))
            E={x for t,x in P}|({0} if live else set())
            assert E
            if first:assert first in P or any(s==first[1] for _,s in P)
            certified=len(E)==1 and 0 not in E
            cert=next(iter(E)) if certified else 0
            for y in (k[:4],'all'):
                c=groups[y];c['n']+=1
                c['atomic']+=first is not None;c['terminal']+=bool(sign(bs))
                c['certain_sign']+=certified;c['certain_signature']+=certified and len(P)==1
                c['certain_but_earlier_possible']+=certified and first is not None and min(t for t,_ in P)<first[0]
                c['certain_sign_not_atomic']+=certified and (first is None or cert!=first[1])
                c['atomic_uncertain']+=first is not None and not certified
                c['atomic_vs_terminal_opposite']+=first is not None and first[1]*sign(bs)==-1
                c['certified_vs_terminal_opposite']+=cert*sign(bs)==-1
                c.update(ex)
    assert groups['all']['n']==312
    return groups
if __name__=='__main__':print(json.dumps(run(sys.argv[1]),indent=2))
