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
from research.s3r_exotic.pegstress_h1_238 import source as pegs
from research.s3r_exotic.perpdistance_h1_230 import exact
tape=pegs(Path(source))
orig=t-3600
want=orig[:,None]-np.array([2,1,10,9])*3600
assert (want<orig[:,None]).all()
x=np.round(np.abs(exact(tape,want)-1),10)
fresh=np.isfinite(x).all(1)
use=fresh&(x[:,0]>=.0005)&(x[:,1]<=.0002)
delayed=fresh&(x[:,2]>=.0005)&(x[:,3]<=.0002)
single=fresh&(x[:,0]<=.0002)&(x[:,1]>=.0005)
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
 for k,m in {"cut":np.zeros(len(t),bool),"vote":np.ones(len(t),bool),"same_support":fresh,"return_to_band":use,"witness":delayed,"outward":single}.items():
  dd0=np.where(m[sel],decision[sel],ref);good=dd0==yy;delta=good.astype(int)-g0.astype(int);pp=np.where(m[sel],prob[sel],p0)
  boot=50*(dd(M@(delta*yy))/dd(M@yy)+dd(M@(delta*~yy))/dd(M@~yy))
  scores[k]=dict(ba=float(50*(good[yy].mean()+good[~yy].mean())),brier=float(((pp-yy)**2).mean()),accepted=int((sel&m).sum()),repair=int(((dd0!=ref)&good).sum()),harm=int(((dd0!=ref)&~good).sum()),ci95=np.quantile(boot,[.025,.975]).tolist(),pool_vote_agree=int((((pp>th[sel])==dd0)).sum()))
 out[year]=dict(n=int(sel.sum()),scores=scores)
print(json.dumps(out,indent=2))
