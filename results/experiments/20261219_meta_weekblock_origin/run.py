"""Nested extrema-token path, native daily bars, fail closed on frozen-label disagreement."""
import hashlib, json, sys, itertools

def geometry(seq):
 assert len(seq)>=7
 x=tuple(seq[:7]); i=x.index(min(x)); j=x.index(max(x)); dist=j-i
 return (int(dist>0)-int(dist<0),dist)
for v in itertools.product(range(3),repeat=7):
 f=geometry(v); assert geometry(v+(-999,999))==geometry(tuple(x+5 for x in v))==f
 if v.count(min(v))==v.count(max(v))==1: assert geometry(v[::-1])==tuple(-k for k in f)

from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler

def date(y): return int(np.datetime64(f"{y}-01-01","s").astype(int))
d=86400
data={}; hashes={}
for yr in (2017,2018,2019,2020,2021):
 p=Path(sys.argv[1] if yr<2020 else sys.argv[3])/f"{yr}.json"; b=p.read_bytes()
 hashes[str(yr)]=hashlib.sha256(b).hexdigest()
 x=json.loads(b)["data"]; assert x["pair"]=="BTC/USD"
 rows=x["ohlc"]; assert [int(r["timestamp"]) for r in rows]==list(range(date(yr),date(yr+1),d))
 for r in rows:
  val=np.array([float(r[k]) for k in ("open","high","low","close","volume")])
  o,h,l,c,v=val; assert np.isfinite(val).all() and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
  data[int(r["timestamp"])]=val
assert hashes["2019"]=="ab042e9d8c852655ec208635db78b672100a3f78df446b8f7de083bac519d9ef"
with np.load(Path(sys.argv[2]),allow_pickle=False) as z:
 hh=hashlib.sha256()
 for k in z.files:hh.update(k.encode());hh.update(z[k].tobytes())
 assert hh.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 ticks=z["t"]; assert ticks.max()<date(2022)
 idx=np.array([i for i,t in enumerate(ticks) if t<date(2022) and all(t-j*d in data for j in range(1,9))])
 t=ticks[idx]; y=z["y"][idx]; prior=z["prior"][idx]; twin=z["additive"][idx]
 q=np.array([data[i-d][3]>data[i-2*d][3] for i in t])
 tr=t<date(2020); dv=~tr
 mismatch=q!=y
 if mismatch.any():
  print(json.dumps({"status":"label gate failed","train":int(tr.sum()),"dev":int(dv.sum()),"train_mismatches":int((mismatch&tr).sum()),"dev_mismatches":int((mismatch&dv).sum()),"hashes":hashes,"bank_logical_sha256":hh.hexdigest()},indent=2))
  sys.exit(0)

def chart(origin):
 c=np.log([data[origin-i*d][3] for i in range(7,0,-1)])
 c-=c[0]
 static=np.array([c[-1],np.ptp(c),np.abs(np.diff(c)).sum()])
 return static,np.array(geometry(c)),np.array(geometry(c[[0,3,1,4,2,5,6]]))
S,F,D=(np.stack(a) for a in zip(*(chart(i-d) for i in t)))
def logit(q):
 q=np.clip(q,1e-6,1-1e-6); return np.log(q/(1-q))
off=logit(twin)-logit(prior)
def fit(X):
 x=StandardScaler().fit(X[tr]).transform(X)
 x=np.c_[np.ones(len(x)),x]; X=x[tr];Y=y[tr];o=off[tr]
 def score(w):
  l=o+X@w
  return (np.mean(np.logaddexp(0,l)-Y*l)+.0015*(w[1:]@w[1:]),
     X.T@(expit(l)-Y)/len(Y)+.003*np.r_[0,w[1:]])
 opt=minimize(score,np.zeros(x.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12})
 assert opt.success; return off[dv]+x[dv]@opt.x>0
q=y[dv];base=twin[dv]>prior[dv];days=(t[dv]-t[dv][0])//(7*d);n=int(days.max())+1
sample=np.random.default_rng(20219).integers(0,n,(2000,n))
def score(p,base=base):
 def ba(a):return 50*(np.mean(a[q])+np.mean(~a[~q]))
 change=p.astype(int)-base.astype(int)
 stats=np.array([np.bincount(days,weights=w,minlength=n) for w in [q,~q,change*q,-change*~q]])
 up,down,rup,rdown=stats[:,sample].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return {"ba":ba(p),"repairs":int(((p==q)&(base!=q)).sum()),"harms":int(((p!=q)&(base==q)).sum()),"lower95_vs_TWIN_pp":float(np.quantile(50*(rup/up+rdown/down),.05))}
pred={"TWIN":base,"static":fit(S),"order":fit(np.c_[S,F]),"permuted":fit(np.c_[S,D])}
res={k:score(a) for k,a in pred.items()}
pair={k:score(pred["order"],pred[k])["lower95_vs_TWIN_pp"] for k in ("static","permuted")}
audit={}
for a in range(7):
 days=(t[dv]-t[dv][0]+a*d)//(7*d);n=int(days.max())+1
 sample=np.random.default_rng(20219).integers(0,n,(2000,n))
 audit[str(a)]={k:score(pred["order"],pred[k])["lower95_vs_TWIN_pp"] for k in ("TWIN","static","permuted")}
assert audit["0"]["TWIN"]==res["order"]["lower95_vs_TWIN_pp"] and audit["0"]["permuted"]==pair["permuted"]
print(json.dumps({"status":"scored after exact labels","train":int(tr.sum()),"dev":int(dv.sum()),"hashes":hashes,"bank_logical_sha256":hh.hexdigest(),"synthetic_prefixes":3**7,"pair_lower_order_pp":pair,"rows":res,"block_origin_audit_pp":audit},indent=2))
