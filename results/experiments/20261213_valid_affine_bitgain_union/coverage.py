from pathlib import Path
from hashlib import sha256
import json
import numpy as np
P=[
('exotic54/private_predictions.npz','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'),
('experiments-local/affinebreak938/a/private_predictions.npz','6509d1a91ed4281ce6bfd7e3d3f3e172f338dc0eeffd0d618a5fea04b9652a96'),
('experiments-local/bitgain944/a/private_predictions.npz','30285f0d2624fc0fdba72ca659457843f0d87bf12c99a22504ff0fab13cc0a64')]
def read(s,h,keys):
    f=Path(s);assert sha256(f.read_bytes()).hexdigest()==h
    with np.load(f) as z:return [z[k].ravel() for k in keys]
t,y,p,q=read(*P[0],('t','y','prior','cut'))
a,b=[read(*f,('t','y','prior','base','cross')) for f in P[1:]]
assert len(t)==43800 and t.max()<1640995200 and set(y)=={False,True}
assert all(x.dtype==z.dtype and x.tobytes()==z.tobytes() for r in (a,b) for x,z in zip(r,(t,y,p,q)))
y=y.astype(bool);base=q>p; good=base==y
A=(a[4]>p)!=base;B=(b[4]>p)!=base
assert [(int((x&~good).sum()),int((x&good).sum())) for x in (A,B)]==[(45,40),(45,40)]
w=np.where(y,.5/y.sum(),.5/(~y).sum())
_,g=np.unique((t-3600).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
rng=np.random.default_rng(20261213); sample=rng.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=y==v)[sample].sum(axis=1) for v in (0,1)])
assert (den>0).all()
def vals(x):
    delta=np.where(good,-1,1)*x
    s=np.array([np.bincount(g,weights=(y==v)*delta)[sample].sum(axis=1) for v in (0,1)])
    return dict(ba_pct=100*float(w@(good^x)),ci_pts=(100*np.quantile((s/den).mean(axis=0),[.025,.975])).tolist(),
      byclass=[[int((x&~good&(y==v)).sum()),int((x&good&(y==v)).sum())] for v in (0,1)])
print(json.dumps(dict(cut_pct=100*float(w@good),a=vals(A),b=vals(B),AND=vals(A&B),OR=vals(A|B),
     oracle=100*float(w@(good|A|B))),indent=2))
