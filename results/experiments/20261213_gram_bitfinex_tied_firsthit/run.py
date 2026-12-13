import sys,json,hashlib
from pathlib import Path
from collections import Counter,defaultdict
from decimal import Decimal
P={'2017-10-02':'89895216e256665a846d38d8098e5028cfad8d504aa3c2475fa725e1e50eb61a','2019-01-03':'928830dacefb9d2941bcadb0f18066dc15e21a7ff327bf809d2fb022871bb653','2021-07-01':'185755df63afdbd0e7ec338f5f013a3134c1e9dc0813b157344ed1ce4dd8e41e'}
def sign(x):return (x>0)-(x<0)
def nominal(seq,h):
    b=0
    for v in seq:
        b+=v
        if abs(b)>=h:return sign(b)
    return 0
def possible(v,b,h):
    total=b+sum(v); signs=set()
    if b+sum(x for x in v if x>0)>=h:signs.add(1)
    if b+sum(x for x in v if x<0)<=-h:signs.add(-1)
    if not signs:return {0},False
    if abs(total)>=h or max(map(abs,v))>=2*h:return signs,False
    keys=tuple(sorted(set(v))); start=tuple(v.count(k) for k in keys)
    visited=set();todo=[(start,b)]
    while todo:
        n,pos=todo.pop()
        if n in visited:continue
        if not any(n):return signs|{0},False
        if len(visited)>=20000:return signs|{0},True
        visited.add(n)
        for i,k in enumerate(keys):
            if n[i] and abs(pos+k)<h:
                todo.append((n[:i]+(n[i]-1,)+n[i+1:],pos+k))
    return signs,False
assert possible([2,-2],0,2)==({-1,1},False)
assert possible([.1,.1],0,1)==({0},False)
assert possible([1,1,-1],0,2)==({0,1},False)
def per_minute(blocks,h):
    R={0};b=0;limit=0
    for v in blocks:
        if 0 not in R:break
        u,c=possible(v,b,h);R=(R-{0})|u;b+=sum(v);limit+=int(c)
    api=nominal((q for v in blocks for q in v),h)
    end=nominal((sum(v) for v in blocks),h)
    assert api in R
    return R,api,end,limit
def run(folder):
    folder=Path(folder); out={}
    for d,sha in P.items():
        raw=(folder/(d+'.json')).read_bytes();assert hashlib.sha256(raw).hexdigest()==sha
        a=json.loads(raw,parse_float=Decimal)
        W=defaultdict(lambda:defaultdict(list))
        for i,t,v,p in a:W[t//60000][t].append(v)
        arm={}
        for h in (Decimal('.1'),Decimal(1)):
            C=Counter();mix=Counter()
            for xs in W.values():
                z,p,q,u=per_minute([v for t,v in sorted(xs.items())],h)
                mix['|'.join(map(str,sorted(z)))]+=1
                C['nominal_vs_endpoint']+=p!=q
                C['certain_passage']+=len(z)==1 and 0 not in z
                C['certain_absence']+=z=={0}
                C['ambiguous']+=len(z)>1
                C['endpoint_not_possible']+=q not in z
                C['nonexact_groups']+=u
            arm[str(h)]=dict(counts=C,masks=mix)
        out[d]=arm
    print(json.dumps(out,indent=2))
if __name__=='__main__':run(sys.argv[1])
