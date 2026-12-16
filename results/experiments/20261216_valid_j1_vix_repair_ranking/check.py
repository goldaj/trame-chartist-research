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
r=np.array([a[d]/b[d] for d in ks]);level=np.array([a[d] for d in ks])
for year in (2020,2021):
 sel=test&av&fresh&delta&(t>=int(np.datetime64(f"{year}-01-01","s").astype("int64")))&(t<int(np.datetime64(f"{year+1}-01-01","s").astype("int64")))
 iy=np.flatnonzero(sel); answer=(exp[iy]>th[iy])==y[iy]
 pg=np.flatnonzero(answer);ng=np.flatnonzero(~answer)
 groups=t[iy].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([groups==k for k in np.unique(groups)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)));W=M[I].sum(1)
 pp=W[:,pg];nn=W[:,ng];den=pp.sum(1)*nn.sum(1);ev=den>0
 out1={}
 for k,s in {"ratio":r[q[iy]],"delayed":r[q[iy]-5],"vix_level":level[q[iy]],"age":orig[iy]-ts[q[iy]]}.items():
  z=s[pg,None]-s[ng][None,:]
  u=(z>0)+.5*(z==0)
  boot=((pp@u)*nn).sum(1)[ev]/den[ev]
  out1[k]=dict(auc=float(u.mean()),ci95=np.quantile(boot,[.025,.975]).tolist(),pairs=int(u.size),ties=int((z==0).sum()))
 out[year]=dict(n=len(iy),repairs=len(pg),damage=len(ng),empty_bootstraps=int((~ev).sum()),score=out1)
print(json.dumps(out,indent=2))
