import sys,runpy,contextlib,io,json
import numpy as np
p=sys.argv.pop(1)
with contextlib.redirect_stdout(io.StringIO()):
    z=runpy.run_path(p)
t=z["test"];orig=z["orig"][t];y=z["yy"][t];base=z["b0"][t];thr=z["pp"][t]
pair=z["arms"]["pair"][t];q=z["arms"]["CUT"][t]
assert len(y)==2207 and orig.max()<1640995200
a=pair>thr
rng=np.random.default_rng(20261211)
out={}
for d in (1,3,7,14):
    group=(orig-orig.min())//(86400*d)
    b=[np.flatnonzero(group==k) for k in np.unique(group)]
    boot=[]
    for _ in range(4000):
        i=np.concatenate([b[j] for j in rng.integers(len(b),size=len(b))])
        boot.append((z["ba"](a[i],y[i])-z["ba"](base[i],y[i]),float(np.mean((pair[i]-y[i])**2-(q[i]-y[i])**2))))
    out[d]={"blocks":len(b),"diff95":np.nanquantile(boot,[.025,.975],axis=0).tolist()}
groups=orig.astype("datetime64[s]").astype("datetime64[M]")
out["drop_one_month"]={str(d):z["ba"](a[groups!=d],y[groups!=d])-z["ba"](base[groups!=d],y[groups!=d]) for d in np.unique(groups)}
print(json.dumps(out))
