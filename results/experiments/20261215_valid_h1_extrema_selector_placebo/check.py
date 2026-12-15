import contextlib,hashlib,io,json,sys
from pathlib import Path
import numpy as np
p=Path(sys.argv.pop(1)); raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()==sys.argv.pop(1)
z={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(raw.decode(),str(p),'exec'),z)
Q=z['q'];m=z['m'];d=z['d'][Q];Y=z['Y'][Q];s=z['s'];t=z['t']
a=s[Q]>0;b=t[Q]>0; x=z['L']['o'][Q]; month=x.astype('datetime64[s]').astype('datetime64[M]')
part=np.digitize(np.abs(s[Q]),np.quantile(np.abs(s[m]),[1/3,2/3]))
sel=(z['prob'][Q]>.5)&d;assert sel.sum()==211
cells=[np.flatnonzero(d&(month==k)&(part==j)&(a==h)) for k in np.unique(month) for j in range(3) for h in (False,True)]
assert sum(map(len,cells))==int(sum(d));cells=[i for i in cells if len(i)]
w=np.where(Y,.5/sum(Y),.5/sum(~Y));base=a==Y
def score(mask):
    assert np.all(~mask|d)
    h=np.where(mask,b,a)==Y
    return (float(w@h),int(sum(h&~base)),int(sum(base&~h)))
rng=np.random.default_rng(20261215)
R=[]
for _ in range(128):
    p=np.zeros(len(Y),bool)
    for i in cells:
        p[i]=np.roll(sel[i],rng.integers(len(i)))
        assert sum(p[i])==sum(sel[i])
    R.append(score(p))
v=score(sel);A=np.array(R)
print(json.dumps(dict(baseline=float(w@base),actual=v,placebo_med=np.median(A,axis=0).tolist(),
  placebo_BA_90=np.quantile(A[:,0],[.05,.95]).tolist(),at_least_as_good=int(sum(A[:,0]>=v[0]-1e-12)),
  switches=int(sel.sum()),n=len(Y),group_count=len(cells),nontrivial_cells=int(sum(0<sum(sel[i])<len(i) for i in cells)),seed=20261215),indent=2))
