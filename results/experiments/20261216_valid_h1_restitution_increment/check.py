import sys,json
import numpy as np
from pathlib import Path
from hashlib import sha1
file0,file1,model,loader=sys.argv[1:]
def run(file,sha):
 b=Path(file).read_bytes()
 assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==sha
 s=b.decode().replace(" out={}"," capture(t,y,thr,test,avail,pred)\n return\n out={}",1)
 s=s.replace('"responses":responses}', '"responses":responses,"capture":capture}')
 got=[]
 def capture(*v):got.append(v)
 sys.argv=[file,model,loader]
 exec(compile(s,file,"exec"),{"__name__":"__main__","capture":capture})
 assert len(got)==1
 return got[0]
t,y,th,te,a,A=run(file0,"aeb9f995b10b0f056d4df8932670e5c433503bf5")
u,l,k,tf,b,B=run(file1,"eb6733787e8164808bbdfa8a0364ad5d81c9d146")
for x,z in [(t,u),(y,l),(th,k),(te,tf),(A["cut"],B["cut"])]:np.testing.assert_equal(x,z)
C=(A["cut"]>th)==y
union=C|np.logical_or.reduce([(A[k]>th)==y for k in ("expert","price","fixed")])
def ba(g,w):return float(50*(g[w&y].mean()+g[w&~y].mean()))
years=t.astype("datetime64[s]").astype("datetime64[Y]")
out={}
for yr,s0,s1 in [(2020,55.968912293414384,56.199),(2021,54.12924641510345,53.540)]:
 yr0=years==np.datetime64(str(yr),"Y")
 assert abs(ba((B["recovery"]>th)==y,te&yr0)-s0)<1e-10
 assert abs(ba((A["expert"]>th)==y,te&yr0)-s1)<.001
 w=yr0&te&a&b
 m=t[w].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([m==z for z in np.unique(m)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 yy=y[w];D=lambda v:(M@v)[I].sum(1)
 out[yr]=dict(n=int(w.sum()),cut=ba(C,w),base_oracle=ba(union,w),fits={})
 inc={}
 for key in ("recovery","mirror","fixed","rotate"):
  G=(B[key]>th)==y
  U=G&~union
  inc[key]=U[w]
  out[yr]["fits"][key]=dict(unique_correct=int((U&w).sum()),score=ba(G,w),ceiling=ba(union|G,w))
 for name in ("mirror","fixed","rotate"):
  Z=inc["recovery"].astype(int)-inc[name].astype(int)
  out[yr]["fits"][name]["recovery_relative_ci"]=np.quantile(50*(D(Z*yy)/D(yy)+D(Z*~yy)/D(~yy)),[.025,.975]).tolist()
print(json.dumps(out,indent=2))
