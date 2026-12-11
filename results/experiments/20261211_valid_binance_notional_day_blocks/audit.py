import runpy,sys,contextlib,io,json,itertools
import numpy as np
p=sys.argv.pop(1)
with contextlib.redirect_stdout(io.StringIO()):
    z=runpy.run_path(p)
d,y,b,q,n,l,m=map(np.asarray,zip(*z["coh"]));y=y.astype(bool);b=b.astype(bool);n=n.astype(bool)
def ba(v,l):return .5*(v[l].mean()+(~v[~l]).mean())
ids=np.unique(d);blocks=[np.flatnonzero(d==q) for q in ids];point=ba(n,y)-ba(b,y)
r=[np.concatenate(k) for k in itertools.product(blocks,repeat=len(ids))]
delta=np.array([ba(n[i],y[i])-ba(b[i],y[i]) for i in r]);score=np.array([ba(n[i],y[i]) for i in r])
changes=(n==y).astype(float)-(b==y)
changes*=np.where(y,.5/y.sum(),.5/(~y).sum())
net=np.array([changes[i].sum() for i in blocks])
flips=np.asarray(list(itertools.product([-1,1],repeat=len(ids))))@net
print(json.dumps(dict(dates=len(ids),draws=len(r),delta=point,delta95=np.quantile(delta,[.025,.975]).tolist(),lower_one_sided_95=np.quantile(score,.05),swap_one_sided=(flips>=point-1e-12).mean())))
