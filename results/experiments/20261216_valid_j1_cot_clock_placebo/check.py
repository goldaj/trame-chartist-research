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
from research.s3r_exotic.cotmargin_h1_272 import source,arms,check_arms
check_arms()
xx=run(x,"06b2f03655e1294c359f96c3c0720851aa746cfa")
t,y,th,test,av,P=xx
dates,releases,net,pins=source(Path(v))
orig=t-86400
features,fresh,i=arms(orig,np.ones(len(orig)),dates,releases,net)
q=np.maximum(i,2)
assert (releases[0][q[fresh]]<=orig[fresh]).all()
base=P["twin"]; exp=P["pressure"]; delta=(exp>th)!=(base>th)
use=fresh&(net[q]>net[q-1]);late=fresh&(net[q-1]>net[q-2])
out={}
def ep(y):return int(np.datetime64(f"{y}-01-01","s").astype("int64"))
for year in (2020,2021):
 sel=test&av&(t>=ep(year))&(t<ep(year+1))
 yy=y[sel]; thh=th[sel]; bb=base[sel]>thh; xx=exp[sel]>thh
 a=fresh[sel]; e,inv=np.unique(i[sel][a],return_inverse=True)
 g=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([g==v for v in np.unique(g)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)));dd=lambda z:z[I].sum(1)
 d={}
 for name,signal in {"new":net[e]>net[e-1],"prior":net[e-1]>net[e-2]}.items():
  val=[]; covered=[]
  for k in range(len(e)):
   m=np.zeros(len(yy),bool); m[a]=np.roll(signal,k)[inv]
   z=np.where(m,xx,bb)==yy
   val.append(float(50*(z[yy].mean()+z[~yy].mean())))
   covered.append(int(m.sum()))
   if k==0:
    boot=50*(dd(M@(z*yy))/dd(M@yy)+dd(M@(z*~yy))/dd(M@~yy))
    lo=float(np.quantile(boot,.05))
  d[name]=dict(observed=val[0],lower95=lo,observed_active=covered[0],n_rot=len(val),n60=int(sum(v>=60-1e-10 for v in val)),ge_observed=int(sum(v>=val[0]-1e-10 for v in val)),min=float(min(val)),median=float(np.median(val)),max=float(max(val)),minactive=min(covered),maxactive=max(covered))
 out[year]=dict(n=len(yy),support=int(a.sum()),editions=len(e),rot=d)
print(json.dumps(out,indent=2))
