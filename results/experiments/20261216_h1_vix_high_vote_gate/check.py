from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
x,y,z,parent,loader,source=sys.argv[1:]
def run(file,sha):
 a=Path(file).read_bytes()
 assert sha1(f"blob {len(a)}\0".encode()+a).hexdigest()==sha
 s=a.decode()
 assert s.count(" out={}")==1
 s=s.replace(" out={}"," capture(t,y,thr,test,avail,pred)\n return\n out={}")
 s=s.replace('"responses":responses}', '"responses":responses,"capture":capture}')
 got=[]
 def capture(t,y,h,test,avail,p):
  got.append((t,y,h,test,avail,p))
 sys.argv=[file,parent,loader]
 exec(compile(s,file,"exec"),{"__name__":"__main__","capture":capture})
 assert len(got)==1
 return got[0]
p=run(x,"e9b277378da3837cd9528346afd09453f8e41dd5")
q=run(y,"85444767ad6ed56b616bfae711fc550b47e09a30")
r=run(z,"2b6f2ce3bb816a5cff1f7fec0de1146d015f5bb9")
for e in (q,r):
 for a,b in zip(p[:5],e[:5]):np.testing.assert_array_equal(a,b)
 np.testing.assert_array_equal(p[-1]["cut"],e[-1]["cut"])
t,y,th,test,av,P=p
Q,R=q[-1],r[-1]
def ep(s):return int(np.datetime64(s,"s").astype("int64"))
from csv import DictReader
from hashlib import sha256
F={"VIXCLS":"12c41074c6ddbac7c8ded2b7894947821765933abf9acd035a7ef8cfc25ecd57","VXVCLS":"66dfb34f4d37ac9ae782431e52b108751935e81ccdc2318e57f2bfa7723336e4"}
def read(k):
 path=Path(source)/(k+".csv")
 assert sha256(path.read_bytes()).hexdigest()==F[k]
 with path.open() as f:
  return {r["observation_date"]:float(r[k]) for r in DictReader(f) if r[k] not in ("",".")}
a=read("VIXCLS");b=read("VXVCLS");ks=sorted(a.keys()&b.keys())
assert all("2012-01-01"<=d<="2021-12-31" for d in ks)
ts=np.array(ks,dtype="datetime64[D]").astype("int64")

orig=(t-3600)//86400
at=np.searchsorted(ts,orig-2,side="right")-1
q=np.maximum(at,0)
assert np.all(ts[q[at>=0]]<=orig[at>=0]-2)
fresh=(at>=5)&(orig-ts[q]<=5)
vix=np.array([a[d] for d in ks])
use=fresh&(vix[q]>24); delayed=fresh&(vix[np.maximum(0,q-5)]>24)
base=P["cut"];votes=np.stack([P["last_crossing"],Q["oriented"],R["joint"]])
prob=votes.mean(0);decision=(votes>th).sum(0)>=2
out={}
for year in (2020,2021):
 sel=test&av&(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01"))
 yy=y[sel];ref=base[sel]>th[sel];g0=ref==yy;p0=base[sel]
 groups=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([groups==k for k in np.unique(groups)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)));dd=lambda z:z[I].sum(1)
 scores={}
 for k,m in {"cut":np.zeros(len(t),bool),"vote":np.ones(len(t),bool),"same_support":fresh,"vix":use,"witness":delayed}.items():
  dd0=np.where(m[sel],decision[sel],ref);good=dd0==yy;delta=good.astype(int)-g0.astype(int);pp=np.where(m[sel],prob[sel],p0)
  boot=50*(dd(M@(delta*yy))/dd(M@yy)+dd(M@(delta*~yy))/dd(M@~yy))
  scores[k]=dict(ba=float(50*(good[yy].mean()+good[~yy].mean())),brier=float(((pp-yy)**2).mean()),accepted=int((sel&m).sum()),repair=int(((dd0!=ref)&good).sum()),harm=int(((dd0!=ref)&~good).sum()),ci95=np.quantile(boot,[.025,.975]).tolist(),pool_vote_agree=int((((pp>th[sel])==dd0)).sum()))
 out[year]=dict(n=int(sel.sum()),scores=scores)
print(json.dumps(out,indent=2))
