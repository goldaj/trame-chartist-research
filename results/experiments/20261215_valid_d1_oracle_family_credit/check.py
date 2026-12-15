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

    from itertools import permutations
    families=[("intervals", [j for k,j in existing.items() if k.startswith("intervals:")]),
              ("signed_volume", [j for k,j in existing.items() if k.startswith("signed_volume:")]),
              ("hist", [v["hist"]]),("forward", [v["forward"]])]
    for k,j in families:assert j
    new=np.array([(~(ref==y))&(np.asarray(vals)==y).any(0) for name,vals in families])
    n=new.sum(0)
    sh=(new*(w/np.maximum(n,1))).sum(1)
    brute=np.zeros(4)
    for perm in permutations(range(4)):
        cover=np.zeros(len(y),bool)
        for i in perm:
            brute[i]+=w@(new[i]&~cover)
            cover|=new[i]
    np.testing.assert_allclose(sh,brute/24)
    assert abs(float(sh.sum()+w@(ref==y))-f['total'])<1e-10
    detail={name:dict(shapley_points=float(sh[i]),sole_cases=int(sum(new[i]&(n==1))),
        sole_points=float(w@(new[i]&(n==1))),twin_plus_alone=float(w@((ref==y)|new[i])))
        for i,(name,_) in enumerate(families)}
    out[key]=dict(n_days=len(y),n_repairable=int(sum(n>0)),score_twin=float(w@(ref==y)),score_full=f['total'],by_family=detail,
                  families_per_repair={str(i):int(sum(n==i)) for i in range(1,5)})
print(json.dumps(out,indent=2))
