from pathlib import Path
from hashlib import sha256
import json
import numpy as np
P=[
('exotic54/private_predictions.npz','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'),
('experiments-local/latticescale957/one/private_predictions.npz','0b9641e88325a1168f3ddd2720c950de98cfcb7df9b7bad8c12a537fa7d0125d'),
('experiments-local/latticeclock959/one/private_predictions.npz','2f7ac470de6f87ea9685217354cf752be324d39f23e70cc392138e501c0a02b3')]
def read(s,h):
    f=Path(s);assert sha256(f.read_bytes()).hexdigest()==h
    with np.load(f) as z:return {k:z[k].ravel() for k in z.files}
ref,old,new=list(map(lambda x:read(*x),P))
t,y,p,q=[ref[k] for k in ('t','y','prior','cut')]
assert len(t)==43800 and t.max()<1640995200 and set(y)=={False,True}
assert all(a.dtype==b.dtype and a.tobytes()==b.tobytes() for r in (old,new) for a,b in zip((t,y,p,q),[r[k] for k in ('t','y','prior','base')]))
assert old['hour_long'].tobytes()==new['hour_long'].tobytes()
y=y.astype(bool); w=np.where(y,.5/y.sum(),.5/(~y).sum())
_,g=np.unique((t-3600).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
rng=np.random.default_rng(20261213); sample=rng.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=y==v)[sample].sum(axis=1) for v in (0,1)])
assert (den>0).all()
def good(a):return ((a>p)==y).astype(int)
def val(a):return dict(ba_pct=100*float(w@good(a)),brier=float(np.mean((a-y)**2)))
def ci(delta):
    s=np.array([np.bincount(g,weights=(y==v)*delta)[sample].sum(axis=1) for v in (0,1)])
    return dict(pts=100*float(w@delta),ci95_pts=(100*np.quantile((s/den).mean(axis=0),[.025,.975])).tolist(),
                n_changed=int((delta!=0).sum()),better=int((delta==1).sum()),worse=int((delta==-1).sum()))
fo,fn=old['cross'],new['cross']; go,gn=old['gateonly_long'],new['gateonly_long']
d1=good(fo)-good(go);d2=good(fn)-good(gn);c=good(fn)-good(fo)
assert np.count_nonzero(c)==724
print(json.dumps(dict(CUT=val(q),hour=val(new['hour_long']),old=val(fo),new=val(fn),
 old_gate=val(go),new_gate=val(gn),old_fine=ci(d1),new_fine=ci(d2),
 interaction=ci(d2-d1),clock=ci(c)),indent=2))
