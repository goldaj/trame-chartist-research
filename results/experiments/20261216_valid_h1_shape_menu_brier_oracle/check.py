from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
x,y,z,parent,loader=sys.argv[1:]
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
out={}
for year in (2020,2021):
 sel=test&av&(t>=ep(f"{year}-01-01"))&(t<ep(f"{year+1}-01-01"))
 yy=y[sel];h=th[sel];base=P["cut"][sel]
 arrays={"real":np.stack([base,P["last_crossing"][sel],Q["oriented"][sel],R["joint"][sel]]),
         "witness":np.stack([base,P["rotated_order"][sel],Q["mirror_local"][sel],R["phase_witness"][sel]])}
 baseline=(base-yy)**2
 stats={};oracle={}
 for name,a in arrays.items():
  signs=a>h
  unanimous=np.all(signs==signs[:1],axis=0)
  drop=baseline-((a-yy)**2).min(0)
  assert (drop>=0).all()
  oracle[name]=drop
  stats[name]=dict(unanimous=int(unanimous.sum()),brier_pool=float(((a.mean(0)-yy)**2).mean()),oracle_brier=float((baseline-drop).mean()),unanimous_gain_total=float(drop[unanimous].sum()/len(yy)),disagreement_gain_total=float(drop[~unanimous].sum()/len(yy)),share_unanimous=float(drop[unanimous].sum()/drop.sum()))
 groups=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([groups==i for i in np.unique(groups)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)));dd=lambda z:z[I].sum(1)
 diff=oracle["real"]-oracle["witness"]
 out[year]=dict(n=int(len(yy)),cut_brier=float(baseline.mean()),stats=stats,oracle_gain_real_vs_witness=float(diff.mean()),ci95=np.quantile(dd(M@diff)/dd(M.sum(1)),[.025,.975]).tolist())
print(json.dumps(out,indent=2))
