from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
x,v,p,b=sys.argv[1:]
def run(file,sha):
 frozen=Path(file).read_bytes()
 assert sha1(f"blob {len(frozen)}\0".encode()+frozen).hexdigest()==sha
 s=frozen.decode().replace(' out={}',' capture(t,y,thr,test,avail,pred)\n  return\n out={}',1)
 # Put only the capture/return inside the parent main(), suppress its summary.
 s=s.replace('  return\n out={}',' return\n out={}',1)
 s=s.replace('"hour_features":hour_features}', '"hour_features":hour_features,"capture":capture}')
 got=[]
 def capture(t,y,th,test,av,pred):
  got.append((t,y,th,test,av,pred))
 sys.argv=[file,p,b]
 exec(compile(s,file,"exec"),{"__name__":"__main__","capture":capture})
 assert len(got)==1
 return got[0]
from research.s3r_exotic.pegstress_h1_238 import source
from research.s3r_exotic.perpdistance_h1_230 import exact
xx=run(x,"06b2f03655e1294c359f96c3c0720851aa746cfa")
t,y,th,test,av,P=xx
tape=source(Path(v))
orig=t-86400
keys=orig[:,None]-np.arange(1,49)*3600
assert (keys<orig[:,None]).all()
z=exact(tape,keys)
fresh=np.isfinite(z).all(1)
def cross(u):return (u.max(1)>=1.0005)&(u.min(1)<=.9995)
a=z[:,:24];old=z[:,24:]
use=fresh&cross(a);late=fresh&cross(old)
spread=fresh&(np.round(np.ptp(a,axis=1),10)>=.001)
assert not (use&~spread).any()
base=P["twin"]; exp=P["pressure"]
out={}
def ba(g,y):return float(50*(g[...,y].mean(-1)+g[...,~y].mean(-1))) if g.ndim==1 else 50*(g[...,y].mean(-1)+g[...,~y].mean(-1))
def ep(y):return int(np.datetime64(f"{y}-01-01","s").astype("int64"))
for year in (2020,2021):
 sel=test&av&(t>=ep(year))&(t<ep(year+1))
 yy=y[sel]; thh=th[sel]; bb=base[sel]>thh; xx=exp[sel]>thh
 a=fresh[sel]; flag=spread[sel]
 g=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([g==v for v in np.unique(g)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)));dd=lambda z:z[I].sum(1)
 truth=np.where(flag,xx,bb)==yy
 observed=ba(truth,yy)
 boot=50*(dd(M@(truth*yy))/dd(M@yy)+dd(M@(truth*~yy))/dd(M@~yy))
 rng=np.random.default_rng(20261216)
 W=np.zeros((4000,len(g)),bool)
 for m in M.astype(bool):
  i=np.flatnonzero(m&a)
  if not len(i):continue
  shift=rng.integers(len(i),size=4000)
  W[:,i]=flag[i][(np.arange(len(i))[None,:]-shift[:,None])%len(i)]
  assert np.all(W[:,i].sum(1)==flag[i].sum())
 assert not W[:,~a].any()
 b0=ba(np.where(W,xx,bb)==yy,yy)
 leave=[ba(truth[~m],yy[~m]) for m in M.astype(bool)]
 out[year]=dict(n=len(yy),observed=observed,lower95=float(np.quantile(boot,.05)),
  placebo_median=float(np.median(b0)),placebo95=np.quantile(b0,[.025,.975]).tolist(),n60=int(sum(b0>=60-1e-10)),ge=int(sum(b0>=observed-1e-10)),
  leave_min=float(min(leave)),leave_max=float(max(leave)),leave_below60=int(sum(r<60 for r in leave)))
print(json.dumps(out,indent=2))
