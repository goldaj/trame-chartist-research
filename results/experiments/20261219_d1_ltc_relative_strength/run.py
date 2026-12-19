"""LTC/BTC relative strength, native daily bars, fail closed on frozen-label disagreement."""
import hashlib, json, sys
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
LTC={}; hashes_ltc={}; counts_ltc={}
for yr in (2018,2019,2020,2021):
 p=Path(sys.argv[4])/f"{yr}.json"; b=p.read_bytes()
 hashes_ltc[str(yr)]=hashlib.sha256(b).hexdigest()
 x=json.loads(b)["data"]; assert x["pair"]=="LTC/USD"
 times=[int(z["timestamp"]) for z in x["ohlc"]]
 assert times==sorted(set(times)) and all(date(yr)-d<=a<date(yr+1) and a%d==0 for a in times)
 counts_ltc[str(yr)]=sum(date(yr)<=a for a in times)
 for z in x["ohlc"]:
  if int(z["timestamp"]) < date(yr): continue
  o,h,l,c,v=[float(z[k]) for k in ("open","high","low","close","volume")]
  assert np.isfinite([o,h,l,c,v]).all() and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
  LTC[int(z["timestamp"])]=c
with np.load(Path(sys.argv[2]),allow_pickle=False) as z:
 hh=hashlib.sha256()
 for k in z.files:hh.update(k.encode());hh.update(z[k].tobytes())
 assert hh.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 ticks=z["t"]; assert ticks.max()<date(2022)
 idx=np.array([i for i,t in enumerate(ticks) if date(2018)<=t<date(2022) and all(t-j*d in data for j in (1,2,3,5,9,10,12)) and all(t-j*d in LTC for j in (2,3,5,9,10,12))])
 t=ticks[idx]; y=z["y"][idx]; prior=z["prior"][idx]; twin=z["additive"][idx]
 q=np.array([data[i-d][3]>data[i-2*d][3] for i in t])
 tr=t<date(2020); dv=~tr
 mismatch=q!=y
 if mismatch.any():
  print(json.dumps({"status":"label gate failed","train":int(tr.sum()),"dev":int(dv.sum()),"train_mismatches":int((mismatch&tr).sum()),"dev_mismatches":int((mismatch&dv).sum()),"hashes":hashes,"bank_logical_sha256":hh.hexdigest()},indent=2))
  sys.exit(0)

def chart(origin):
 def returns(A, a, key):
  return np.array([np.log(key(A[a-d])/key(A[a-j*d])) for j in (2,4)])
 q=returns(data,origin,lambda row:row[3])
 r=returns(LTC,origin,float)-q
 old=returns(LTC,origin-7*d,float)-returns(data,origin-7*d,lambda row:row[3])
 oo,hi,lo,cc,v=data[origin-d]
 return np.r_[q,np.log(hi/lo)],r,old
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
pred={"TWIN":base,"static":fit(S),"ltc_residual":fit(np.c_[S,F]),"stale_week":fit(np.c_[S,D])}
res={k:score(a) for k,a in pred.items()}
pair={k:score(pred["ltc_residual"],pred[k])["lower95_vs_TWIN_pp"] for k in ("static","stale_week")}
print(json.dumps({"status":"scored after exact labels","train":int(tr.sum()),"dev":int(dv.sum()),"hashes":hashes,"bank_logical_sha256":hh.hexdigest(),"pair_lower_ltc_pp":pair,"ltc_hashes":hashes_ltc,"ltc_rows":counts_ltc,"rows":res},indent=2))
