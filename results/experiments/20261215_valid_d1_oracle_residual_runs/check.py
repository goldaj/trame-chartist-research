from pathlib import Path
from hashlib import sha1
import numpy as np
import sys,json

def read(i,hash):
    b=Path(sys.argv[i]).read_bytes()
    assert sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==hash
    return b.decode()
P=read(3,'a4e9b9769a9ff40215d747110286e7c8eb78b987')
L=read(4,'179236e3f78796cc1c838046fcaf366b5a44f593')
NATIVE={}
hook="        first=game['intervals'];"
assert P.count(hook)==1
P=P.replace(hook,"        BANK[str(start)]=(game['intervals']['t'],game['intervals']['y'],game['intervals']['cut'],bank)\n"+hook)
P=P.replace("    print(json.dumps(out,indent=2))","    pass")
exec(P,{"__name__":"__main__","BANK":NATIVE})
TRACE={}
needle="        hit[names]=hits"
assert L.count(needle)==1 and L.count("    return dict(n_possible")==1
L=L.replace("    yy=y[test]; res={}; hit={}","    yy=y[test]; res={}; hit={}; voted={}")
L=L.replace(needle,needle+"\n        voted[names]=votes.copy()")
L=L.replace("    return dict(n_possible","    TRACE[str(start)]=(t[test],y[test],voted)\n    return dict(n_possible")
L=L.replace("    print(json.dumps(out,indent=2))","    pass")
exec(L,{"__name__":"__main__","TRACE":TRACE})
out={}
for key,(t,y,ref,existing) in NATIVE.items():
    u,z,v=TRACE[key]
    np.testing.assert_array_equal(t,u);np.testing.assert_array_equal(y,z)
    np.testing.assert_array_equal(ref,v['TWIN'])
    assert np.all(t<1640995200)
    # Register distinct votes and exclude any exact antonym.
    menu=[ref]
    for v0 in existing.values():
        assert v0.any() and (~v0).any()
        assert not any(np.all(x!=v0) for x in menu)
        if not any(np.array_equal(x,v0) for x in menu):menu.append(v0)
    for k in ('hist','forward','reversed'):
        assert v[k].any() and (~v[k]).any() and not any(np.all(x!=v[k]) for x in menu)
    w=np.where(y,50/y.sum(),50/(~y).sum())
    base=(np.asarray(menu)==y).any(0)
    a=base|(v['hist']==y)
    def inc(test):
        gain=(~a)&(test==y)
        return dict(total=float(w@(a|gain)),new=int(sum(gain)),points=float(w@gain))
    f=inc(v['forward']);r=inc(v['reversed'])

    age=t.astype('datetime64[s]').astype('datetime64[M]')
    fail=(~a)&(v['forward']!=y)
    assert abs(float(w@(~fail))-f['total'])<1e-10
    step=np.diff(t)==86400
    run=0;longest=0
    for i,b in enumerate(fail):
        run=(run if i and step[i-1] else 0)+1 if b else 0
        longest=max(run,longest)
    adj=lambda x:int(sum(x[:-1]&x[1:]&step))
    count=adj(fail)
    rng=np.random.default_rng(20261215)
    slots=[np.flatnonzero((y==i)&(ref==j)) for i in [True,False] for j in [True,False]]
    check=[]
    for _ in range(512):
        s=fail.copy()
        for ids in slots:
            s[ids]=rng.permutation(s[ids])
        assert sum(s)==sum(fail)
        check.append(adj(s))
    out[key]=dict(n=len(y),oracle=f['total'],failures=int(sum(fail)),longest=longest,
        months_with_errors=len(np.unique(age[fail])),months=len(np.unique(age)),pairs=count,
        reference_quantiles=np.quantile(check,[.025,.5,.975]).tolist(),reference_ge=int(sum(np.asarray(check)>=count)))
print(json.dumps(out,indent=2))
