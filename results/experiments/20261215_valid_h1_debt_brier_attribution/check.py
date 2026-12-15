from pathlib import Path
import contextlib,hashlib,io,json,runpy,sys
import numpy as np
p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()=="4d145f7326d7d379c332bf59b420756f8acf74f5518dfbbadd57401a1d9c9298"
with contextlib.redirect_stdout(io.StringIO()):
    a=runpy.run_path(str(p))
t,y,p,q=[a[x] for x in ("t","y","p","q")]
Y=a["Y"]; M=a["M"];assert max(t)<1640995200 and len(t)==43800
D=q>p;w=np.where(y,.5/sum(y),.5/sum(~y));good=D==y
_,g=np.unique(t//604800,return_inverse=True)
J=np.bincount(g)
rg=np.random.default_rng(20261215)
ix=rg.integers(len(J),size=(1200,len(J)));N=J[ix].sum(1)
def ci(v):
    z=np.bincount(g,weights=v)
    return np.quantile(z[ix].sum(1)/N,[.025,.975]).tolist()
scores={}
for k in ("ordered","canonical_sort"):
    r=M[k];change=(r>p)!=D
    v=(r-y)**2-(q-y)**2
    stayed=np.where(change,0,v);cross=np.where(change,v,0)
    np.testing.assert_equal(stayed+cross,v)
    R=np.where(change,q,r);assert np.array_equal(R>p,D)
    np.testing.assert_allclose((R-y)**2-(q-y)**2,stayed,atol=1e-16)
    h=(r>p)==y
    scores[k]=dict(changed=int(change.sum()),repair=int(sum(h&~good)),harm=int(sum(~h&good)),
      full=float(v.mean()),same=float(stayed.mean()),cross=float(cross.mean()),
      ci_full=ci(v),ci_same=ci(stayed),ci_cross=ci(cross),
      annual={int(j):[float(x[Y==j].mean()) for x in (v,stayed,cross)] for j in np.unique(Y)},
      two_arm_oracle=float(w[good|h].sum()))
print(json.dumps(dict(n=len(y),baseline=float(np.mean((q-y)**2)),scores=scores),indent=2))
