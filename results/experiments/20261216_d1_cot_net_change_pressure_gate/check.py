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
for year in (2020,2021):
 sel=test&av&(t>=int(np.datetime64(f"{year}-01-01","s").astype("int64")))&(t<int(np.datetime64(f"{year+1}-01-01","s").astype("int64")))
 yy=y[sel];h=th[sel];p0=base[sel]; ref=p0>h
 groups=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([groups==k for k in np.unique(groups)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)));dd=lambda z:z[I].sum(1)
 models={"twin":base,"unrestricted":exp,"same_support":np.where(fresh,exp,base),"inversion":np.where(use,exp,base),"witness":np.where(late,exp,base)}
 scores={}
 good0=ref==yy
 for k,pred in models.items():
  pp=pred[sel]; D=pp>h; G=D==yy; df=G.astype(int)-good0.astype(int); loss=(p0-yy)**2-(pp-yy)**2
  bs=50*(dd(M@(df*yy))/dd(M@yy)+dd(M@(df*~yy))/dd(M@~yy))
  scores[k]=dict(ba=float(50*(G[yy].mean()+G[~yy].mean())),brier=float(((pp-yy)**2).mean()),repair=int(((D!=ref)&G).sum()),harm=int(((D!=ref)&~G).sum()),ci95=np.quantile(bs,[.025,.975]).tolist(),gain_brier_ci=np.quantile(dd(M@loss)/dd(M.sum(1)),[.025,.975]).tolist())
 out[year]=dict(n=int(sel.sum()),fresh=int((sel&fresh).sum()),use=int((sel&use).sum()),witness=int((sel&late).sum()),editions=int(np.unique(i[sel&fresh]).size),scores=scores)
print(json.dumps(out,indent=2))
