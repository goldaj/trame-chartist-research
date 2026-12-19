from pathlib import Path
import numpy as np
from scipy.special import expit
import sys,hashlib,json
h=3600
p=Path(sys.argv[1]);hh=hashlib.sha256(p.read_bytes()).hexdigest()
assert hh=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
def dt(s):return int(np.datetime64(s,"s").astype(int))
with np.load(p,allow_pickle=False) as z:
 t=z["t"];assert int(t.max())<dt("2022-01-01")
 I=(t>=dt("2020-01-01"));t=t[I];y=z["y"][I];cut=z["cut"][I];prior=z["prior"][I]
assert len(t)==17520 and np.all(np.diff(t)>0)
def logit(q):
 a=np.clip(q,1e-6,1-1e-6); return np.log(a/(1-a))
m=logit(cut)-logit(prior)
assert np.array_equal(m>0,cut>prior)
def update(q,lag):
 b=0.;j=0;z=[]
 for i,cl in enumerate(t):
  origin=cl-h
  while j<len(t) and t[j]<origin-lag*h:
   assert j<i
   b=.999*b+.008*(q[j]-expit(m[j]+b))
   j+=1
  z.append(m[i]+b)
 return np.asarray(z)
a=update(y,0);d=update(y,24)
i=len(y)//2;tilt=y.copy();tilt[i:]=~tilt[i:]; prefix=t-h<=t[i]
assert np.array_equal(update(tilt,0)[prefix],a[prefix])
base=m>0;week=(t-t[0])//604800;n=int(week.max())+1
ix=np.random.default_rng(7611).integers(0,n,(2000,n))
def ba(a):return float(50*(a[y].mean()+(~a[~y]).mean()))
def bound(a,b):
 x=a.astype(int)-b.astype(int)
 stats=np.array([np.bincount(week,weights=w,minlength=n) for w in [y,~y,x*y,-x*~y]])
 up,down,rup,rdown=stats[:,ix].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return float(np.quantile(50*(rup/up+rdown/down),.05))
out={}
for k,v in {"CUT":m,"online":a,"delay24":d}.items():
 q=v>0
 out[k]={"ba":ba(q),"shifted_brier":float(np.mean((expit(v)-y)**2)),"repairs":int(((q==y)&(base!=y)).sum()),"harms":int(((q!=y)&(base==y)).sum()),"lower95_vs_CUT_pp":bound(q,base)}
print(json.dumps({"n":len(t),"causal_prefix":int(prefix.sum()),"holes_hours_without_labels":int((np.diff(t)//h-1).sum()),"bank_sha256":hh,"rows":out,"online_vs_delay_lower_pp":bound(a>0,d>0)},indent=2))
