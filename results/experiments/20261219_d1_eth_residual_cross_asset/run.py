"""Strictly settled 30-day ETH residual as a BTC J+1 input."""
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
 i=np.array([i for i,t in enumerate(ticks) if t<utc(2020) and all(t-j*D in BTC and t-j*D in ETH for j in range(1,42))])
 t=ticks[i];frozen=z["y"][i];prior=z["prior"][i];twin=z["additive"][i]
o=t-D;tr=t<utc(2019); dv=o>=utc(2019)
assert int(o[tr].min())>=int(np.datetime64("2018-02-01","s").astype(int))
assert np.all(~(tr&dv))
assert np.array_equal(frozen,np.array([BTC[a][3]>BTC[a-D][3] for a in o]))
def calc(a):
 x=np.diff(np.log([BTC[a-j*D][3] for j in range(33,1,-1)]))
 y=np.diff(np.log([ETH[a-j*D][3] for j in range(33,1,-1)]))
 assert len(x)==31 and len(y)==31
 X=x[:-1]-x[:-1].mean();Y=y[:-1]-y[:-1].mean()
 assert X@X>0
 beta=(X@Y)/(X@X)
 val=y[-1]-y[:-1].mean()-beta*(x[-1]-x[:-1].mean())
 rms=np.sqrt(np.mean((Y-beta*X)**2))
 return [x[-1],x[-7:].sum(),np.abs(x[-7:]).sum()],[val,val/max(1e-8,rms)]
S,V=(np.stack(z) for z in zip(*(calc(a) for a in o)))
stale=np.stack([calc(a-7*D)[1] for a in o])
def logit(q):
 q=np.clip(q,1e-6,1-1e-6); return np.log(q/(1-q))
off=logit(twin)-logit(prior)
def fit(F):
 U=StandardScaler().fit(F[tr]).transform(F)
 U=np.c_[np.ones(len(U)),U]; X=U[tr]; y=frozen[tr]; f=off[tr]
 def loss(w):
  l=f+X@w
  return (float(np.mean(np.logaddexp(0,l)-y*l)+.0015*(w[1:]@w[1:])),X.T@(expit(l)-y)/len(y)+.003*np.r_[0,w[1:]])
 opt=minimize(loss,np.zeros(X.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12});assert opt.success
 return (off[dv]+U[dv]@opt.x)>0
truth=frozen[dv];base=twin[dv]>prior[dv]; week=(t[dv]-t[dv][0])//(7*D); nw=int(week.max())+1
idx=np.random.default_rng(18531).integers(0,nw,(2000,nw))
def metric(p):
 jump=p.astype(int)-base.astype(int)
 a=np.array([np.bincount(week,weights=w,minlength=nw) for w in [truth,~truth,jump*truth,-jump*~truth]])
 up,down,rup,rdn=a[:,idx].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return {"ba":50*(float(np.mean(p[truth]))+float(np.mean(~p[~truth]))),
  "repairs":int(((p==truth)&(base!=truth)).sum()),"harms":int(((p!=truth)&(base==truth)).sum()),
  "lower95_vs_TWIN_pp":float(np.quantile(50*(rup/up+rdn/down),.05))}
res={k:metric(p) for k,p in {"TWIN":base,"static":fit(S),"ETH_residual":fit(np.c_[S,V]),"stale_ETH_residual":fit(np.c_[S,stale])}.items()}
print(json.dumps({"train":int(tr.sum()),"dev":int(dv.sum()),"excluded_boundary":int((~tr&~dv).sum()),"native_sha256":hashes,"bitstamp_bank_logical_sha256":hh.hexdigest(),"rows":res},indent=2))
