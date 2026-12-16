from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
x,p,b=sys.argv[1:]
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
xx=run(x,"06b2f03655e1294c359f96c3c0720851aa746cfa")
t,y,th,test,av,P=xx
D=86400
assert np.all(t%D==0)
ed=np.array(["2019-12-08","2020-03-01","2020-04-27","2020-07-30","2020-10-26","2021-01-28","2021-04-27","2021-07-28","2021-10-27"],dtype="datetime64[D]")
from itertools import product
assert np.all(np.diff(ed).astype(int)>=31)
obs=(t//D-1).astype("datetime64[D]")
base=P["twin"]>th
expert=P["pressure"]>th
ds=[-14,-7,7,14]
out={}
for lab in ("2020","2021","all"):
 yr=np.ones(len(t),bool) if lab=="all" else t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(lab,"Y")
 use=yr&test&av; u=y[use];ref=base[use]; alt=expert[use]
 dn=obs[use];E=ed[1:] if lab=="all" else ed[1:][ed[1:].astype("datetime64[Y]")==np.datetime64(lab,"Y")]
 R=alt!=ref
 repair=R&(alt==u); harm=R&(alt!=u)
 w=np.where(u,50/u.sum(),50/(~u).sum())
 def see(date):
  g=(dn-date).astype(int)
  m=(g>=1)&(g<=3)
  assert m.sum()==3
  return np.array([int((repair&m).sum()),int((harm&m).sum()),w@((repair&m).astype(int)-(harm&m).astype(int)),w@(repair&m)])
 real=np.array([see(v) for v in E]).sum(0)
 S=np.array([[see(v+s) for s in ds] for v in E])
 baseline=w@(u==ref)
 if lab=="all":
  assert real[0]==3 and real[1]==2 and abs(baseline-56.316869633452555)<1e-10
 choices=np.array(list(product(range(4),repeat=len(E))))
 trial=S[np.arange(len(E))[None,:],choices].sum(1)
 out[lab]=dict(n=int(use.sum()),events=len(E),baseline=float(baseline),observed=real.tolist(),oracle=float(baseline+real[3]),
  placebos=len(trial),placebo_at_least=np.mean(trial>=real-1e-10,axis=0).tolist(),
  placebo_no_more_harm=float(np.mean(trial[:,1]<=real[1])),median=np.median(trial,axis=0).tolist(),
  simultaneous_repairs_harm=float(np.mean((trial[:,0]>=real[0])&(trial[:,1]<=real[1]))))
print(json.dumps(out,indent=2))
