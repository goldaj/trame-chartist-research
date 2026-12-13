"""Aggregate fixed H+1 quorum votes; no new model or per-origin output."""
import hashlib
import sys
from pathlib import Path

pin = "4d97895845883e628780e2b9dc4de8ae30b06d125a05fe774d53d7dddfb1928a"
source = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(source).hexdigest() == pin
s = source.decode()
for old, new in [
    ('    for k,X in zip(("levels","timing","fracture"),xs):',
     '    flips=[]\n    for k,X in zip(("levels","timing","fracture"),xs):'),
    ('        diff=repair.astype(int)-harm.astype(int)',
     '        flips.append(f != C)\n        diff=repair.astype(int)-harm.astype(int)'),
    ('    print(json.dumps(out,indent=2))', '''
    assert [(a["repair"],a["harm"]) for a in out["arms"].values()]==[(114,137),(127,150),(126,150)]
    count=np.stack(flips).sum(axis=0)
    months=[datetime.fromtimestamp(int(t)-H,timezone.utc).strftime("%Y-%m") for t in h[mon]]
    m=np.unique(months,return_inverse=True)[1]
    draws=np.random.default_rng(20261213).integers(0,m.max()+1,size=(2000,m.max()+1))
    out["number_of_origin_months"]=int(m.max()+1)
    out["quorum"]={}
    for k in (1,2,3):
        changed=count>=k
        f=C^changed
        repair=(f==y)&(C!=y)
        harm=(f!=y)&(C==y)
        d=repair.astype(int)-harm.astype(int)
        sums=np.stack([np.bincount(m,weights=v,minlength=m.max()+1) for v in (d*~y,d*y,~y,y)],axis=1)[draws].sum(axis=1)
        ci=np.quantile((sums[:,0]/sums[:,2]+sums[:,1]/sums[:,3])/2,[.025,.975])
        out["quorum"][k]=dict(ba=ba(f),repair=int(repair.sum()),harm=int(harm.sum()),ci95=ci.tolist(),oracle=ba(C^repair))
    print(json.dumps(out,indent=2))'''),
]:
    assert s.count(old)==1
    s=s.replace(old,new)
sys.argv=[sys.argv[1]]+sys.argv[2:]
exec(compile(s,"quorum_aggregate_only.py","exec"),{"__name__":"__main__"})
