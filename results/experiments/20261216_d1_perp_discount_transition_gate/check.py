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
from research.s3r_exotic.perpdistance_h1_230 import source,exact
xx=run(x,"06b2f03655e1294c359f96c3c0720851aa746cfa")
t,y,th,test,av,P=xx
folder=Path(v)/"perpdistance_sources"
mark,index=source(folder,folder/"perpdistance-pins-2021.json")
origin=t-86400
keys=origin[:,None]-np.arange(1,73)*3600
m=exact(mark,keys)
w=exact(index,keys)
fresh=(np.isfinite(m)&np.isfinite(w)&(m>0)&(w>0)).all(1)
assert (keys<origin[:,None]).all()
state=((m<w).reshape(len(t),3,24).sum(2)>=18)
use=fresh&state[:,0]&~state[:,1]
late=fresh&state[:,1]&~state[:,2]
spread=fresh&state[:,0]
base=P["twin"]; exp=P["pressure"]
out={}
for year,a,z in (("2021H1","2021-01-01","2021-07-01"),("2021H2","2021-07-01","2022-01-01")):
 sel=test&av&(t>=int(np.datetime64(a,"s").astype("int64")))&(t<int(np.datetime64(z,"s").astype("int64")))
 yy=y[sel];h=th[sel];p0=base[sel]; ref=p0>h
 groups=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([groups==k for k in np.unique(groups)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)));dd=lambda z:z[I].sum(1)
 models={"twin":base,"unrestricted":exp,"same_support":np.where(fresh,exp,base),"transition":np.where(use,exp,base),"witness":np.where(late,exp,base),"discount_up":np.where(spread,exp,base)}
 scores={}
 good0=ref==yy
 for k,pred in models.items():
  pp=pred[sel]; D=pp>h; G=D==yy; df=G.astype(int)-good0.astype(int); loss=(p0-yy)**2-(pp-yy)**2
  bs=50*(dd(M@(df*yy))/dd(M@yy)+dd(M@(df*~yy))/dd(M@~yy))
  scores[k]=dict(ba=float(50*(G[yy].mean()+G[~yy].mean())),brier=float(((pp-yy)**2).mean()),repair=int(((D!=ref)&G).sum()),harm=int(((D!=ref)&~G).sum()),ci95=np.quantile(bs,[.025,.975]).tolist(),gain_brier_ci=np.quantile(dd(M@loss)/dd(M.sum(1)),[.025,.975]).tolist())
 out[year]=dict(n=int(sel.sum()),fresh=int((sel&fresh).sum()),use=int((sel&use).sum()),witness=int((sel&late).sum()),discount_days=int((sel&spread).sum()),scores=scores)
print(json.dumps(out,indent=2))
