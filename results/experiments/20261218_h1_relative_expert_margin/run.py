"""Frozen H+1 margin gate. Requires Python and NumPy."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
dt=lambda y:np.datetime64(f"{y}-01-01","s").astype(np.int64)
keys=("cut","hour","whole","min1","min5","only_shape","only_h1","min15")
with np.load(f) as z:
 t=z["t"]; y=z["y"].astype(bool)
 margin=np.array([z[k]-z["prior"] for k in keys])
assert t.min()>=dt(2017) and t.max()<dt(2022) and (np.diff(t)>0).all()
b=margin[0]>0
old=b==y
abs_m=np.abs(margin)
scaled=abs_m/np.maximum(np.median(abs_m[:,t<dt(2019)],axis=1)[:,None],1e-8)
cont=np.r_[False,np.diff(t)==3600]
lagged=np.roll(scaled,1,axis=1)
dis=(margin[1:]>0)!=b
year=[(dt(j)<=t)&(t<dt(j+1)) for j in range(2017,2022)]
test=t>=dt(2020)
assert test.sum()==17520
def bal(c,g):
 return 50*(c[g&y].mean()+c[g&~y].mean())
def metric(g,m):
 return dict(n=int(m.sum()),reference=bal(old,m),score=bal(old^g,m),
  repairs=int((g&m&~old).sum()),harms=int((g&m&old).sum()))
def ci(g):
 yy=y[test];delta=np.where(old[test],-1,1)*g[test]
 rng=np.random.default_rng(1218); vals=[]
 for _ in range(2048):
  ix=((rng.integers(len(delta),size=(730,1))+np.arange(24))%len(delta)).ravel()
  v=yy[ix]
  vals.append(50*(delta[ix][v].mean()+delta[ix][~v].mean()))
 return np.quantile(vals,[.025,.975]).tolist()
out={}
for name,mags,valid in [("normalized",scaled,True),("raw",abs_m,True),("lagged_normalized",lagged,cont)]:
 cand=[]
 for s in (1,1.5,2,3):
  flips=(np.where(dis,mags[1:],-np.inf).max(axis=0)>mags[0]*s)&valid
  train=[metric(flips,m) for m in year[:3]]
  gain=min(row["score"]-row["reference"] for row in train)
  total=min(row["repairs"]+row["harms"] for row in train)
  cand.append((gain,s,total,flips,train))
 ok=[a for a in cand if a[0]>1e-10 and a[2]>=24]
 g=np.zeros_like(b)
 if ok:
  _,s,minimum,g,tr=max(ok,key=lambda a:a[:2])
 else: s=None
 out[name]=dict(threshold=s,train=[dict(threshold=k,minimum_annual_gain=q,minimum_flips=n,metrics=a) for q,k,n,_,a in cand],
  monitor=[metric(g,m) for m in [test,*year[3:]]],interval_pp=ci(g))
print(json.dumps(out,indent=2))
