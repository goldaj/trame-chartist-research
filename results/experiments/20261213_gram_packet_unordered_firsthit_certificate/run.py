from datetime import datetime
import hashlib,json,sys,re
from pathlib import Path
from decimal import Decimal
from collections import defaultdict, Counter
from itertools import combinations_with_replacement,permutations
M=60000000000
def stamp(x):
    m=re.fullmatch(r'(.*)\.(\d{1,9})Z',x)
    return int(datetime.fromisoformat(m[1]+'+00:00').timestamp())*10**9+int(m[2].ljust(9,'0'))
def s(x):return (x>0)-(x<0)
def exact(vals,b,h):
    n=len(vals); end=(1<<n)-1; out=set(); todo=[(0,b)]; seen={0}
    while todo:
        mask,v=todo.pop()
        if mask==end:out.add(0)
        else:
            for j,x in enumerate(vals):
                u=v+x
                if (mask>>j)&1:continue
                if abs(u)>=h:out.add(s(u));continue
                m=mask|(1<<j)
                if m not in seen:seen.add(m);todo.append((m,u))
    return out
def one(vals,b,h):
    for x in vals:
        b+=x
        if abs(b)>=h:return s(b)
    return 0
assert exact([2,-2],0,2)=={-1,1} and exact([1,-1],0,1)=={-1,1}
def fixtures():
    counts=Counter()
    for n in range(1,6):
        for v in combinations_with_replacement((-2,-1,1,2),n):
            for h in (1,2,3):
                for b in range(1-h,h):
                    R=exact(v,b,h); terminal=b+sum(v)
                    assert R=={one(z,b,h) for z in set(permutations(v))}
                    extreme={q for q,w in ((1,b+sum(x for x in v if x>0)),(-1,-b-sum(x for x in v if x<0))) if w>=h}
                    assert extreme==R-{0}
                    counts['cases']+=1
                    counts['multiple_outcomes']+=len(R)>1
                    counts['naive_extra_no_hit']+=abs(terminal)<h and 0 not in R
                    counts['terminal_false_signed_certificate']+=abs(terminal)>=h and len(R)>1
                    counts['only_no_hit']+=R=={0}
    return dict(counts)
def run(path):
    t=Path(path).read_bytes()
    assert hashlib.sha256(t).hexdigest()=='e8c2689369ee09cfb1132496ff4e64b6e0ef2f0d06dac71465e365f19662666b'
    buckets=defaultdict(list)
    for line in t.decode().splitlines():
        if not line:continue
        raw,j=line.split(' ',1);ts=stamp(raw);z=json.loads(j)
        if isinstance(z,dict):continue
        assert z[-2:]==['trade','XBT/USD']
        for p,q,tm,side,*_ in z[1]:
            q=Decimal(q)*10**8
            assert q==q.to_integral_value() and side in ('b','s')
            buckets[ts].append(int(q)*(1 if side=='b' else -1))
    by_min=defaultdict(list)
    for t,b in sorted(buckets.items()):by_min[t//M].append(b)
    empirical={}
    for h in (10000000,100000000):
        C=Counter()
        for blocks in by_min.values():
            b=0;R={0};solid=None
            for v in blocks:
                if 0 not in R:break
                R=(R-{0})|exact(v,b,h)
                b+=sum(v)
            full=sum(map(sum,blocks))
            actual=one((q for v in blocks for q in v),0,h)
            assert actual in R
            C['ambiguous']+=len(R)>1
            C['certain_passage']+=len(R)==1 and 0 not in R
            C['certain_no_passage']+=R=={0}
            C['terminal_same_as_actual']+=actual==(s(full) if abs(full)>=h else 0)
        empirical[h]=dict(C)
    print(json.dumps(dict(synthetic=fixtures(),minutes=len(by_min),receive_blocks=len(buckets),
        mixed_receipt_blocks=sum(min(q)<0<max(q) for q in buckets.values()),empirical=empirical),indent=2))
if __name__=='__main__':run(*sys.argv[1:])
