import builtins,contextlib,hashlib,io,json,sys
from pathlib import Path
import numpy as np
src=Path(sys.argv.pop(1));raw=src.read_bytes()
pin="6a38a79d93efa623c8a1d29b893138505cfc2442a2ca74280612965418e1e144"
assert hashlib.sha256(raw).hexdigest()==pin
def capture(s,f,m):
    mark='    hits=(pred>p[:,None])==y[:,None];'
    if isinstance(s,str) and mark in s and s.startswith("from pathlib import Path\nfrom hashlib import sha256"):
        s=s.replace(mark,"    globals()['bundle']=(t,y,p,q,pred,mo)\n"+mark)
    return builtins.compile(s,f,m)
z={'compile':capture,'__name__':'__main__'}
with contextlib.redirect_stdout(io.StringIO()):
    exec(builtins.compile(raw.decode(),str(src),"exec"),z)
t,y,p,q,P,mo=z["bundle"]
base=q>p; experts=P[:,2:]>p[:,None];F=experts!=base[:,None]
assert len(t)==1826 and experts.shape[1]==3
win=base==y;r=~win
w=np.where(y,.5/y.sum(),.5/(~y).sum());gain=w*r
by={}
for side in (False,True):
    for yr in range(2017,2022):
        m=(base==side)&(t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970==yr)
        X=F[m&r]
        by[f"{yr}/{int(side)}"]=dict(n=int(m.sum()),errors=len(X),any=int(X.any(1).sum()),solo=(X&(X.sum(1)==1)[:,None]).sum(0).tolist())
b=float(w@win);U=F.any(1)
O=b+float(gain@U)
groups=[np.flatnonzero((mo==m)&(base==s)) for m in np.unique(mo) for s in (False,True)]
rng=np.random.default_rng(20261215);W=np.repeat(b,512)
for g in groups:
    if not len(g):continue
    a=np.array([gain[g]@np.roll(U[g],j) for j in range(len(g))])
    W+=a[rng.integers(len(a),size=len(W))]
print(json.dumps(dict(n=len(t),source_sha=pin,base=b,oracle=O,eligible_errors=int(sum(r&U)),
    single=[b+float(gain@v) for v in F.T],
    without=[b+float(gain@np.delete(F,i,axis=1).any(1)) for i in range(3)],
    placebos_ge=int(sum(W>=O-1e-12)),placebo_quantiles=np.quantile(W,[.025,.5,.975]).tolist(),by=by),indent=2))
