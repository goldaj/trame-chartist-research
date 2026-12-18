"""Frozen native BTC static transport to the allowable 2020/21 MONITOR."""
from pathlib import Path
import numpy as np
from sklearn.preprocessing import StandardScaler
from scipy.optimize import minimize
from scipy.special import expit
import sys,hashlib,json

D=86400
def utc(y): return int(np.datetime64(f"{y}-01-01","s").astype(int))
hashes={}
def load(root,pair,years=(2018,2019)):
 A={}
 for year in years:
  p=Path(root)/f"{year}.json";b=p.read_bytes()
  hashes[pair+str(year)]=hashlib.sha256(b).hexdigest()
  x=json.loads(b)["data"]; assert x["pair"]==pair
  assert [int(r["timestamp"]) for r in x["ohlc"]]==list(range(utc(year),utc(year+1),D))
  for r in x["ohlc"]:
   o,h,l,c=(float(r[k]) for k in ("open","high","low","close"))
   assert np.isfinite([o,h,l,c]).all() and 0<l<=min(o,c)<=max(o,c)<=h
   A[int(r["timestamp"])]=[o,h,l,c]
 return A
BTC=load(sys.argv[1],"BTC/USD"); ETH=load(sys.argv[2],"ETH/USD")
assert hashes["BTC/USD2019"]=="ab042e9d8c852655ec208635db78b672100a3f78df446b8f7de083bac519d9ef"
with np.load(sys.argv[3],allow_pickle=False) as z:
 hh=hashlib.sha256()
 for k in z.files:hh.update(k.encode());hh.update(z[k].tobytes())
 assert hh.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 ticks=z["t"]; assert ticks.max()<utc(2022)
 i=np.array([i for i,t in enumerate(ticks) if t<utc(2020) and all(t-j*D in BTC and t-j*D in ETH for j in (1,2,3,5,9))])
 t=ticks[i];frozen=z["y"][i]
o=t-D;tr=t<utc(2019); dv=o>=utc(2019)
assert not (tr&dv).any() and len(t)>710 and np.all(np.diff(t)==D)
def vars(A):
 def chart(d):
  o,h,l,c=A[d];return [np.log(c/o),np.log(h/l),(c-l)/(h-l) if h>l else .5]
 X=np.array([chart(a-D) for a in o])
 F=[]
 for lag in (3,7):
  W=np.array([chart(a-(lag+1)*D) for a in o])
  F.extend([X[:,0]-W[:,0],np.log(np.maximum(X[:,1],1e-8)/np.maximum(W[:,1],1e-8))])
 Y=np.array([A[a][3]>A[a-D][3] for a in o]); persist=np.array([A[a-D][3]>A[a-2*D][3] for a in o])
 return X,np.column_stack([X,*F]),Y,persist
assets={"BTC":vars(BTC),"ETH":vars(ETH)}
assert np.array_equal(assets["BTC"][2],frozen)
def fit(X,y,Z):
 sc=StandardScaler().fit(X); X=sc.transform(X);Z=sc.transform(Z)
 X=np.c_[np.ones(len(X)),X];Z=np.c_[np.ones(len(Z)),Z]
 def loss(w):
  l=X@w
  return (np.mean(np.logaddexp(0,l)-y*l)+.0015*(w[1:]@w[1:]),X.T@(expit(l)-y)/len(y)+.003*np.r_[0,w[1:]])
 opt=minimize(loss,np.zeros(X.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12}); assert opt.success
 return Z@opt.x>0
# First verify exact 2018 training identity and the parent 2019 BTC→ETH DEV replay.
assert hashes["BTC/USD2018"]=="bbbdafc4ed9c907508658897f0a8952d5a0ded98b2d6b5acd8b79ba49db981fe"
assert hashes["ETH/USD2018"]=="2aa1f38e2566710a5e97f59df331fd7b1f00d55f59c422cc933b274abe3261e4"
assert hashes["ETH/USD2019"]=="f4ada6dd9ca7b847d8b04ce91bb732572aef10b8bd14974fd3264ca7622488f2"
assert int(tr.sum())==356 and int(dv.sum())==364
def ba(p,y):return 50*(float(np.mean(p[y]))+float(np.mean(~p[~y])))
BX,_,BY,_=assets["BTC"];EX,_,EY,_=assets["ETH"]
old=fit(BX[tr],BY[tr],BX[dv]); parent=ba(old,BY[dv]); assert abs(parent-57.869922630560936)<1e-9

late=load(sys.argv[4],"BTC/USD",(2020,2021)); all_eth=BTC|late
closes=np.arange(utc(2020),utc(2022),D,dtype=int)
origin=closes-D
assert all(int(a) in all_eth and int(a-D) in all_eth and int(a-2*D) in all_eth for a in origin)
def chart(d):
 o,h,l,c=all_eth[d];return [np.log(c/o),np.log(h/l),(c-l)/(h-l) if h>l else .5]
P=np.array([chart(a-D) for a in origin])
y=np.array([all_eth[a][3]>all_eth[a-D][3] for a in origin]);persist=np.array([all_eth[a-D][3]>all_eth[a-2*D][3] for a in origin])
with np.load(sys.argv[3],allow_pickle=False) as z:
 t=z["t"];i=np.searchsorted(t,closes);assert np.array_equal(t[i],closes)
 q=z["y"][i]; wrong=int((q!=y).sum())
 if wrong:
  print(json.dumps({"status":"label gate failed","n":len(q),"mismatches":wrong,"hashes":hashes}));sys.exit(0)
 ref=z["additive"][i]>z["prior"][i]
preds={"TWIN":ref,"BTC_2018_static":fit(BX[tr],BY[tr],P),"persist":persist,"down":np.zeros(len(y),bool)}
def report(mask):
 q=y[mask]; base=preds["TWIN"][mask]; t=closes[mask]
 week=(t-t[0])//(7*D); n=int(week.max())+1
 j=np.random.default_rng(81719).integers(0,n,(2000,n))
 out={}
 for k,p in preds.items():
  p=p[mask]; change=p.astype(int)-base.astype(int)
  vals=np.array([np.bincount(week,weights=w,minlength=n) for w in [q,~q,change*q,-change*~q]])
  up,dn,rup,rdn=vals[:,j].sum(2)
  assert (up>0).all() and (dn>0).all()
  out[k]={"ba":ba(p,q),"repairs":int(((p==q)&(base!=q)).sum()),"harms":int(((p!=q)&(base==q)).sum()),
   "lower95_vs_TWIN_pp":float(np.quantile(50*(rup/up+rdn/dn),.05))}
 return {"n":int(mask.sum()),"up":int(q.sum()),"results":out}
print(json.dumps({"train_each":int(tr.sum()),"parent_2019_reproduced":parent,"hashes":hashes,"bank_logical_sha256":hh.hexdigest(),
 "pooled":report(np.ones(len(y),bool)),"2020":report(closes<utc(2021)),"2021":report(closes>=utc(2021))},indent=2))
