"""Currency-normalized native BTC/ETH direction transfer; no market actions."""
from pathlib import Path
import numpy as np
from sklearn.preprocessing import StandardScaler
from scipy.optimize import minimize
from scipy.special import expit
import sys,hashlib,json

D=86400
def utc(y): return int(np.datetime64(f"{y}-01-01","s").astype(int))
hashes={}
def load(root,pair):
 A={}
 for year in (2018,2019):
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
week=(t[dv]-t[dv][0])//(7*D); nw=int(week.max())+1
idx=np.random.default_rng(81719).integers(0,nw,(2000,nw))
def metric(p,y,b):
 jump=p.astype(int)-b.astype(int)
 a=np.array([np.bincount(week,weights=w,minlength=nw) for w in [y,~y,jump*y,-jump*~y]])
 up,down,rup,rdown=a[:,idx].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return {"ba":50*(float(np.mean(p[y]))+float(np.mean(~p[~y]))),
  "repairs_vs_native_static":int(((p==y)&(b!=y)).sum()),"harms_vs_native_static":int(((p!=y)&(b==y)).sum()),
  "lower95_vs_native_static_pp":float(np.quantile(50*(rup/up+rdown/down),.05))}
out={}
for asset,other in (("BTC","ETH"),("ETH","BTC")):
 x,f,y,pp=assets[asset]; xx,ff,yy,_=assets[other]
 models={"persistence":pp[dv],"native_static":fit(x[tr],y[tr],x[dv]),"native_grammar":fit(f[tr],y[tr],f[dv]),
  "transfer_static":fit(xx[tr],yy[tr],x[dv]),"transfer_grammar":fit(ff[tr],yy[tr],f[dv])}
 out[asset]={k:metric(p,y[dv],models["native_static"]) for k,p in models.items()}
print(json.dumps({"train_each":int(tr.sum()),"dev_each":int(dv.sum()),"excluded_boundary":int((~tr&~dv).sum()),"native_sha256":hashes,"bitstamp_bank_logical_sha256":hh.hexdigest(),"rows":out},indent=2))
