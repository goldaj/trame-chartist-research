import hashlib, json, sys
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
 hh=hashlib.sha256()
 for k in z.files:hh.update(k.encode());hh.update(z[k].tobytes())
 assert hh.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 ticks=z["t"];assert ticks.max()<d("2022-01-01")
 idx=(ticks>=d("2020-01-01"));t=ticks[idx]
 assert len(t)==731
 y=z["y"][idx];pred=z["additive"][idx];prior=z["prior"][idx]
 x=logit(pred)-logit(prior)
 assert np.array_equal(x>0,pred>prior)
g=t<d("2021-01-01")
o={}
for name,v in {"all":np.ones(len(t),bool),"2020":g,"2021":~g}.items():
 p,c=best(x[v],y[v]);o[name]={"n":int(v.sum()),"TWIN":ba(x[v]>0,y[v]),"one_threshold_oracle":p}
 if name=="2020":old=c
o["2021"]["threshold_from_2020"]=ba(x[~g]>old,y[~g])
print(json.dumps({"rows":o,"bank_sha256":hh.hexdigest()},indent=2))
