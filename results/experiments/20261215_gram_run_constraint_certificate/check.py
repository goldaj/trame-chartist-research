from functools import lru_cache
from itertools import product
from collections import Counter
import json
A=(-2,-1,0,1,2)
L=6
def sign(a):return (a>0)-(a<0)
def allowed(mode,p,x):
    return not p or not x or mode==0 or (p!=x if mode==1 else sign(p)!=sign(x))
@lru_cache(None)
def bounds(mode,prev,n):
    if n==0:return (0,0)
    vals=[(x,bounds(mode,x,n-1)) for x in A if allowed(mode,prev,x)]
    return min(x+b[0] for x,b in vals), max(x+b[1] for x,b in vals)
def certificate(mode,w):
    s=0;p=0
    for t,x in enumerate(w,1):
        if not allowed(mode,p,x):return None
        s+=x
        p=x
        lo,hi=bounds(mode,p,L-t)
        if s+lo>0 or s+hi<0:
            return t, (1 if s+lo>0 else -1)
    return None
def legal(mode,w):
    return all(allowed(mode,p,x) for p,x in zip((0,)+w,w))
def test():
    for mode in range(3):
        for p in A:
            for n in range(L+1):
                vals=[sum(w) for w in product(A,repeat=n) if
                      all(allowed(mode,a,b) for a,b in zip((p,)+w,w))]
                assert (min(vals),max(vals))==bounds(mode,p,n)
                assert min(vals)==-bounds(mode,-p,n)[1]
    fixture=(2,0,2,0,2)
    assert certificate(0,fixture)==(5,1) and certificate(2,fixture)==(4,1)
    assert certificate(0,(2,1,-1,0)) is None
test()
out={}
for mode in (1,2):
    c=Counter();adv=Counter(); times=Counter(); error_times=Counter()
    for w in product(A,repeat=L):
        ok=legal(mode,w)
        c['words']+=1
        c['legal']+=ok
        res=certificate(mode,w);ref=certificate(0,w)
        if ref and ref[0]<L and ok:c['early_witness_on_legal']+=1
        if not res or res[0]>=L:continue
        t,val=res
        assert certificate(mode,w[:t])==res
        assert certificate(mode,w[:t]+tuple(-x for x in w[t:]))==res
        if ok:
            times[t]+=1
            c['early_legal']+=1
            assert val==sign(sum(w))
            t0=ref[0] if ref else L
            assert t<=t0
            c['strict_lead_on_legal']+=t<t0
            adv[t0-t]+=1
        else:
            c['early_illegal']+=1
            if val!=sign(sum(w)):
                c['false_early_illegal']+=1
                error_times[t]+=1
    out[mode]=dict(c,lead_distribution=dict(sorted(adv.items())),
                   legal_emission_time=dict(sorted(times.items())),
                   off_model_false_time=dict(sorted(error_times.items())))
print(json.dumps(out,indent=2))
