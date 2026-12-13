from pathlib import Path
from hashlib import sha256
import json
import numpy as np
P=[
('daily39/private_predictions.npz','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'),
('experiments-local/latticedaily869/one/private_predictions.npz','1ac197a173fb294b428723f0a0335148327a52946df70e2be427fe76a2e78433'),
('experiments-local/latticeutc871/one/private_predictions.npz','d0d90a6a6c7b079345a4f18cdb8e01e7ad71087aea3885dbffbad09e0ef80e80')]
def read(s,h):
    f=Path(s);assert sha256(f.read_bytes()).hexdigest()==h
    with np.load(f) as z:return {k:z[k].ravel() for k in z.files}
ref,old,new=list(map(lambda x:read(*x),P))
t,y,p,q=[ref[k] for k in ('t','y','prior','additive')]
assert len(t)==1826 and t.max()<1640995200 and set(y)=={False,True}
assert all(a.dtype==b.dtype and a.tobytes()==b.tobytes() for r in (old,new) for a,b in zip((t,y,p,q),[r[k] for k in ('t','y','prior','base')]))
y=y.astype(bool);base=q>p; good=base==y
A=(old['cross']>p)!=base;B=(new['cross']>p)!=base
assert (A^B).sum()==184
w=np.where(y,.5/y.sum(),.5/(~y).sum())
_,g=np.unique((t-86400).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
rng=np.random.default_rng(20261213); sample=rng.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=y==v)[sample].sum(axis=1) for v in (0,1)])
assert (den>0).all()
def vals(x):
    return dict(ba_pct=100*float(w@(good^x)),
      byclass=[[int((x&~good&(y==v)).sum()),int((x&good&(y==v)).sum())] for v in (0,1)])
def compare(a,b):
    delta=(good^a).astype(int)-(good^b).astype(int)
    s=np.array([np.bincount(g,weights=(y==v)*delta)[sample].sum(axis=1) for v in (0,1)])
    return dict(flips=int((a^b).sum()),better=int((delta==1).sum()),worse=int((delta==-1).sum()),
                ci_pts=(100*np.quantile((s/den).mean(axis=0),[.025,.975])).tolist())
fix=[k for k in old if k in new and k in ('grid_long','fixed_long')]
out=dict(twin=100*float(w@good),old=vals(A),new=vals(B),shared=vals(A&B),old_only=vals(A&~B),new_only=vals(B&~A),utc_minus_old=compare(B,A))
if fix:
    oa=(old[fix[0]]>p)!=base; ob=(new[fix[0]]>p)!=base
    out['fixed']=dict(key=fix[0],old=vals(oa),new=vals(ob),utc_minus_old=compare(ob,oa))
print(json.dumps(out,indent=2))
