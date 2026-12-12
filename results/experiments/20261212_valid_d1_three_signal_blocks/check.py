import runpy,sys,json
from itertools import product
import numpy as np
_,pilot,*args=sys.argv;sys.argv=[pilot,*args]
a=runpy.run_path(pilot);ev,o,b,y,v=[a[k] for k in ("ev","o","base","y","votes")]
h=np.where(v>=2,~b,b)
m=o[ev].astype("datetime64[s]").astype("datetime64[M]").astype(str)
keys,ix=np.unique(m,return_inverse=True);assert len(keys)==6
z,l,bb=h[ev],y[ev],b[ev]
ww=[z&l,~z&~l,bb&l,~bb&~l,l,~l,(z==l)&(bb!=l),(z!=l)&(bb==l)]
counts=np.stack([np.bincount(ix,weights=k) for k in ww],axis=1)
def ba(c):return (c[...,0]/c[...,4]+c[...,1]/c[...,5])/2
def delta(c):return ba(c)-ba(c[..., [2,3,0,1,4,5,6,7]])
tot=counts.sum(0);assert abs(ba(tot)-a["out"]["consensus"]["ba"])<1e-14
bb=np.array(list(product(range(6),repeat=6)))
pos=counts[bb].sum(1)
res=delta(pos)
print(json.dumps(dict(n=len(ix),reps=len(res),ci=list(np.quantile(res,[.025,.975])),lower95=float(np.quantile(res,.05)),
   leave=dict(zip(keys,delta(tot-counts))),nature=[int(sum(counts[:,6]>0)),int(sum(counts[:,7]>0))],reach60=float(np.mean(ba(pos)>=.60))),sort_keys=True))
