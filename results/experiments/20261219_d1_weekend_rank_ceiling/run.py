import hashlib, json, sys
import numpy as np
def ba(p,y):return float(50*(p[y].mean()+(~p[~y]).mean()))
def optimize(x,y,w):
 total=y.sum(); non=(~y).sum()
 cuts=[]
 for active in (False,True):
  region=w==active;xs=x[region];ys=y[region]
  u=np.unique(xs);i=np.searchsorted(u,xs)
  a=np.bincount(i,weights=ys,minlength=len(u));b=np.bincount(i,weights=~ys,minlength=len(u))
  scores=50*((ys.sum()-np.r_[0,a.cumsum()])/total+np.r_[0,b.cumsum()]/non)
  levels=np.r_[-np.inf,u]
  s0=50*((ys&(xs>0)).sum()/total+((~ys)&(xs<=0)).sum()/non)
  vals=[(float(v),float(z)) for v,z in zip(scores,levels)]+[(s0,0.)]
  cuts.append(max(vals,key=lambda z:(round(z[0],12),-abs(z[1]),-z[1]))[1])
 return cuts
def apply(x,w,c):return x>np.where(w,c[1],c[0])
x=np.array([-2.,0.,0.,1.,1.,2.]);y=np.array([False,True,False,True,False,True])
w=np.array([False,True,False,True,False,True]); p=apply(x,w,optimize(x,y,w))
assert abs(ba(p,y)-max(ba(apply(x,w,(a,b)),y) for a in [-np.inf,-2.,0.,1.,2.] for b in [-np.inf,-2.,0.,1.,2.]))<1e-9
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
D=86400
w=((t//D-1+3)%7)>=5
assert (d("2020-01-04")//D+3)%7==5
g=t<d("2021-01-01")
out={}
for name,v in {"all":np.ones(len(t),bool),"2020":g,"2021":~g}.items():
 p=apply(x[v],w[v],optimize(x[v],y[v],w[v]))
 out[name]={"n":int(v.sum()),"weekend_origins":int(w[v].sum()),"TWIN":ba(x[v]>0,y[v]),"two_threshold_oracle":ba(p,y[v])}
out["2021"]["thresholds_from_2020"]=ba(apply(x[~g],w[~g],optimize(x[g],y[g],w[g])),y[~g])
print(json.dumps({"rows":out,"bank_sha256":hh.hexdigest()},indent=2))
