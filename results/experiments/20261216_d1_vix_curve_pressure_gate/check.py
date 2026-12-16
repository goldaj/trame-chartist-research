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
from csv import DictReader
from hashlib import sha256
xx=run(x,"06b2f03655e1294c359f96c3c0720851aa746cfa")
t,y,th,test,av,P=xx
F={"VIXCLS":"12c41074c6ddbac7c8ded2b7894947821765933abf9acd035a7ef8cfc25ecd57","VXVCLS":"66dfb34f4d37ac9ae782431e52b108751935e81ccdc2318e57f2bfa7723336e4"}
def read(k):
 path=Path(v)/(k+".csv")
 assert sha256(path.read_bytes()).hexdigest()==F[k]
 with path.open() as f:
  return {r["observation_date"]:float(r[k]) for r in DictReader(f) if r[k] not in ("",".")}
a=read("VIXCLS");b=read("VXVCLS");ks=sorted(a.keys()&b.keys())
assert all("2012-01-01"<=d<="2021-12-31" for d in ks)
ts=np.array(ks,dtype="datetime64[D]").astype("int64")
curve=np.array([a[d]>b[d] for d in ks])
orig=t//86400-1
at=np.searchsorted(ts,orig-2,side="right")-1
q=np.maximum(at,0)
assert np.all(ts[q[at>=0]]<=orig[at>=0]-2)
fresh=(at>=5)&(orig-ts[q]<=5)
base=P["twin"]; exp=P["pressure"]; delta=(exp>th)!=(base>th)
use=fresh&curve[q];late=fresh&curve[np.maximum(0,q-5)]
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
 out[year]=dict(n=int(sel.sum()),fresh=int((sel&fresh).sum()),use=int((sel&use).sum()),witness=int((sel&late).sum()),scores=scores)
print(json.dumps(out,indent=2))
