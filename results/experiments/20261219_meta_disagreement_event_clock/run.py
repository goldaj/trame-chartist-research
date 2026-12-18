"""Use settled disagreements, not the wall clock, to age expert reliability."""
import json, sys, hashlib
from pathlib import Path
import numpy as np

def load(path,hours,base,names):
 p=Path(path)
 with np.load(p,allow_pickle=False) as z:
  hs=hashlib.sha256()
  if hours==1: hs.update(p.read_bytes())
  else:
   for k in z.files: hs.update(k.encode()); hs.update(z[k].tobytes())
  assert hs.hexdigest()==(
   "a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01" if hours==1
   else "9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0")
  t=z["t"]; assert t.max()<int(np.datetime64("2022-01-01","s").astype(int))
  d=int(np.datetime64("2020-01-01","s").astype(int))
  keep=t<d; t=t[keep]; pp=z["prior"][keep]
  q=np.column_stack([z[k][keep] for k in (base,*names)])
  assert np.isfinite(q).all() and np.isfinite(pp).all()
  y=z["y"][keep]; assert y.dtype==bool
 assert np.all(np.diff(t)>0) and np.all(t%(hours*3600)==0)
 ap=q>pp[:,None]
 return t,y,ap[:,0],ap[:,1:],hs.hexdigest()

def assess(t,y,base,p):
 def ba(p):
  return 50*(np.mean(p[y])+np.mean(~p[~y]))
 weeks=(t-t[0])//604800; k=int(weeks.max())+1
 v=p.astype(int)-base.astype(int)
 cells=np.array([np.bincount(weeks,weights=w,minlength=k) for w in [y,~y,v*y,-v*~y]])
 sample=np.random.default_rng(12019).integers(0,k,(2000,k))
 yp,yn,dp,dn=cells[:,sample].sum(axis=2)
 assert (yp>0).all() and (yn>0).all()
 return {"ba":ba(p),"repairs":int(((p==y)&(base!=y)).sum()),
  "harms":int(((p!=y)&(base==y)).sum()),"overrides":int((p!=base).sum()),
  "lower95_pp":float(np.quantile(50*(dp/yp+dn/yn),.05))}

def replay(t,h,base,experts,y,dev_start,mode,wall):
 origin=t-h; known=t+(7*h if mode=="delay" else 0)
 dev=t>=dev_start
 disagree=experts!=base[:,None]; wins=experts==y[:,None]
 decision=base.copy(); success=np.zeros(experts.shape[1]); mass=np.zeros(experts.shape[1])
 p=0; last=origin[0]; g=2**(-1/32)
 for i,o in enumerate(origin):
  cut=min(o,int(origin[dev][0])) if mode=="frozen" else o
  while p<len(t) and known[p]<cut:
   if mode=="wall":
    decay=np.exp2(-(known[p]-last)/wall);success*=decay;mass*=decay;last=known[p]
   a=disagree[p]
   if mode!="wall": success[a]*=g;mass[a]*=g
   success[a]+=wins[p,a];mass[a]+=1.0;p+=1
  if mode=="wall":
   decay=np.exp2(-(o-last)/wall);success*=decay;mass*=decay;last=o
  assert p<=i
  if i and p: assert known[p-1]<cut
  q=success/np.maximum(mass,1e-300)
  eligible=(mass>=16)&(q>=.57)&disagree[i]
  if eligible.any(): decision[i]=experts[i,np.argmax(np.where(eligible,q,-1))]
 return decision

def run(path,hour,base_key,names):
 t,y,base,experts,digest=load(path,hour,base_key,names)
 start=int(np.datetime64("2019-01-01","s").astype(int)); dev=t>=start
 assert int(dev.sum())==(8760 if hour==1 else 365)
 disagree=experts!=base[:,None]
 wall=np.array([32*np.median(np.diff(t[(~dev)&disagree[:,j]])) for j in range(len(names))])
 assert np.isfinite(wall).all() and (wall>0).all()
 preds={"reference":base}
 for m in ("event","wall","delay","frozen"):
  preds[m]=replay(t,hour*3600,base,experts,y,start,m,wall)
 # Truncation check: changing later answers cannot change earlier decisions.
 i=len(t)-32
 altered=y.copy();altered[i:]^=True
 for m in ("event","wall","delay","frozen"):
  assert np.array_equal(replay(t,hour*3600,base,experts,altered,start,m,wall)[:i+1],preds[m][:i+1])
 return {"train":int((~dev).sum()),"dev":int(dev.sum()),"bank_sha256":digest,
         "expert_half_life_sec":dict(zip(names,wall.tolist())),
         "rows":{m:assess(t[dev],y[dev],base[dev],a[dev]) for m,a in preds.items()}}

print(json.dumps({
 "H+1":run(sys.argv[1],1,"cut",("hour","min1","min5","only_shape","only_h1","min15")),
 "J+1":run(sys.argv[2],24,"additive",("daily","compass","price","volume","twin","lean")),
},indent=2))
