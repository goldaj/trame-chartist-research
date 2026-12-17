from fractions import Fraction
from pathlib import Path
import hashlib,json,sys,numpy as np
at=lambda y:int(np.datetime64(f"{y}-01-01","s").astype(int))
src=Path(sys.argv[1])
old=("daily","price","volume")
new=("compass","twin","delayed","lean")
if len(sys.argv)>2:
    new=tuple(sys.argv[3].split(","))
def sig(x,dtype):
    return hashlib.sha256(np.asarray(x,dtype=dtype).tobytes()).hexdigest()
with np.load(src,allow_pickle=False) as z:
    h=hashlib.sha256()
    for k in z.files:
        h.update(k.encode());h.update(z[k].tobytes())
    assert h.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
    t,y,p=z['t'],z['y'],z['prior']
    assert np.isin(y,[0,1]).all() and np.isfinite(p).all()
    y=y.astype(bool)
    assert all(np.isfinite(z[k]).all() for k in (*old,'additive'))
    b=z['additive']>p
    first={k:z[k]>p for k in old}
    if len(sys.argv)==2:
        assert all(np.isfinite(z[k]).all() for k in new)
        second={k:z[k]>p for k in new}
if len(sys.argv)>2:
    assert not set(new).intersection((*old,"additive","constant","prior"))
    with np.load(Path(sys.argv[2]),allow_pickle=False) as z:
        assert np.isin(z['y'],[0,1]).all() and np.array_equal(t,z['t']) and np.array_equal(y,z['y'].astype(bool))
        assert np.array_equal(b,z['additive']>z['prior']) and np.array_equal(p,z['prior'])
        assert all(np.isfinite(z[k]).all() for k in new)
        assert all(np.isfinite(z[k]).all() for k in new)
        second={k:z[k]>p for k in new}
assert t.max()<at(2022) and (np.diff(t)>=86400).all()
def vals(lo,hi):
    k=(t>=at(lo))&(t<at(hi))
    yy=y[k];bb=b[k];tt=t[k]
    classes=[int((yy==j).sum()) for j in (0,1)]
    assert min(classes)>0
    add=lambda q:sum(Fraction(int((q & (yy==c)).sum()),2*n) for c,n in enumerate(classes))
    ccount=lambda q:[int((q & (yy==c)).sum()) for c in (0,1)]
    a=np.stack([q[k] for q in first.values()])
    d=np.stack([q[k] for q in second.values()])
    assert ((a.any(1))&(~a.all(1))).all() and ((d.any(1))&(~d.all(1))).all()
    base=(bb==yy)
    o=(a==yy).any(0)&~base
    n=(d==yy).any(0)&~base&~o
    harm=base&((a!=yy).any(0)|(d!=yy).any(0))
    ref=add(base); pre=ref+add(o); post=pre+add(n); target=Fraction(3,5)
    slack=post-target
    spare=None
    if slack>=0:
        cheapest=sorted(Fraction(1,2*classes[int(c)]) for c in yy[harm])
        spare=0
        for cost in cheapest:
            if cost>slack:break
            slack-=cost
            spare+=1
    return dict(n=int(k.sum()),classes=classes,base_correct=ccount(base),
        base=float(ref),old_ceiling=float(pre),expanded_ceiling=float(post),
        old_repairs=ccount(o),unique_new_repairs=ccount(n),total_available_repairs=ccount(o|n),
        unrepaired=ccount(~(base|o|n)),possible_harms=ccount(harm),best_case_harm_room=spare,
        required_net_lift_fraction=float((target-ref)/(post-ref)) if post>ref and post>=target else None,
        signatures=dict(t=sig(tt,'<i8'),y=sig(yy,'u1'),baseline_decisions=sig(bb,'u1')))
print(json.dumps(dict(old=old,new=new,runs={"2020":vals(2020,2021),"2021":vals(2021,2022),"pooled":vals(2020,2022)}),indent=2))

