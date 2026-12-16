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
xx=run(x,"06b2f03655e1294c359f96c3c0720851aa746cfa"); vv=run(v,"9fcfcd0815d4cd41f0c1122c5b7587e988722e39")
for u,w in zip(xx[:5],vv[:5]):np.testing.assert_array_equal(u,w)
np.testing.assert_array_equal(xx[-1]["twin"],vv[-1]["twin"])
t,y,th,test,av,P=xx
V=vv[-1]
ds=np.stack([q>th for q in (P["twin"],P["pressure"],V["median_volume"])])
def ep(s):return int(np.datetime64(s,"s").astype("int64"))
start=ep("2021-01-01"); day=86400
idx=np.flatnonzero((t>=start)&test&av)
def choose(y):
 good=ds==y; repairs=good[1:]&~good[0]; picks=np.zeros((2,len(idx)),int)
 for z,j in enumerate(idx):
  known=(t>=t[j]-91*day)&(t<=t[j]-day)&test&av
  assert np.where(known)[0][-1]<j
  pos=known&y; neg=known&~y
  assert min(pos.sum(),neg.sum())>0
  for i,q in enumerate([repairs,good[1:]]):
   picks[i,z]=np.argmax(q[:,pos].mean(1)+q[:,neg].mean(1))+1
 return picks
picks=choose(y);mut=y.copy();k=len(idx)//2;mut[idx[k]:]=~mut[idx[k]:]
np.testing.assert_array_equal(picks[:,:k+1],choose(mut)[:,:k+1])
d=ds[:,idx]; yy=y[idx]; hit=d==yy
m=t[idx].astype("datetime64[s]").astype("datetime64[M]"); M=np.asarray([m==z for z in np.unique(m)],int)
ix=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
dd=lambda z:z[ix].sum(1)
def ba(q):return 50*(q[yy].mean()+q[~yy].mean())
res={}
methods=dict(twin=hit[0],pressure=hit[0]|hit[1],volume=hit[0]|hit[2],full=hit.any(0))
for i,k in enumerate(("repair_menu","skill_menu")):methods[k]=hit[0]|hit[picks[i],np.arange(len(idx))]
for name,q in methods.items():
 plus=q&~hit[0]; v=dict(ceiling=ba(q),repairs=[int((plus&yy).sum()),int((plus&~yy).sum())])
 if name in ("repair_menu","skill_menu"):
  j=0 if name=="repair_menu" else 1
  v["selected"]=[int(np.count_nonzero(picks[j]==1)),int(np.count_nonzero(picks[j]==2))]
  v["alone"]=ba(hit[picks[j],np.arange(len(idx))])
 diff=q.astype(int)-methods["skill_menu"].astype(int)
 v["gain_vs_skill_ci"]=np.quantile(50*(dd(M@(diff*yy))/dd(M@yy)+dd(M@(diff*~yy))/dd(M@~yy)),[.025,.975]).tolist()
 res[name]=v
print(json.dumps(dict(n=len(idx),selection_disagreement=int((picks[0]!=picks[1]).sum()),results=res),indent=2))
