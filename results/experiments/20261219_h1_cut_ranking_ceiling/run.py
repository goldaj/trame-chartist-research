import hashlib, json, sys
from pathlib import Path
import numpy as np
def ba(p,y):return float(50*(p[y].mean()+(~p[~y]).mean()))
def best(x,y):
 u=np.unique(x); i=np.searchsorted(u,x)
 a=np.bincount(i,weights=y,minlength=len(u))
 b=np.bincount(i,weights=~y,minlength=len(u))
 scores=50*(1-np.r_[0,a.cumsum()]/a.sum()+np.r_[0,b.cumsum()]/b.sum())
 levels=np.r_[-np.inf,u]
 score0=ba(x>0,y)
 vals=[(float(v),float(z)) for v,z in zip(scores,levels)]+[(score0,0.)]
 s,c=max(vals,key=lambda w:(round(w[0],12),-abs(w[1]),-w[1]))
 assert abs(s-ba(x>c,y))<1e-9
 return s,c
x=np.array([-2.,0.,0.,1.,1.,2.]);y=np.array([False,True,False,True,False,True])
m,c=best(x,y);assert abs(m-max(ba(x>t,y) for t in [-np.inf,-2.,0.,1.,2.,np.inf])) < 1e-9
def d(s):return int(np.datetime64(s,"s").astype(int))
def logit(q):
 u=np.clip(q,1e-6,1-1e-6);return np.log(u/(1-u))
with np.load(sys.argv[1],allow_pickle=False) as z:
 bh=hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()
 assert bh=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
 ticks=z["t"];assert ticks.max()<d("2022-01-01")
 idx=(ticks>=d("2020-01-01"));t=ticks[idx]
 assert len(t)==17520 and np.all(t%3600==0) and np.all(np.diff(t)>0)
 y=z["y"][idx];pred=z["cut"][idx];prior=z["prior"][idx]
 x=logit(pred)-logit(prior)
 assert np.array_equal(x>0,pred>prior)
g=t<d("2021-01-01")
o={}
for name,v in {"all":np.ones(len(t),bool),"2020":g,"2021":~g}.items():
 p,c=best(x[v],y[v]);o[name]={"n":int(v.sum()),"CUT":ba(x[v]>0,y[v]),"one_threshold_oracle":p}
 if name=="2020":old=c
o["2021"]["threshold_from_2020"]=ba(x[~g]>old,y[~g])
print(json.dumps({"rows":o,"bank_sha256":bh},indent=2))
