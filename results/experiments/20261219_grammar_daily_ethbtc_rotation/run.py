"""ETH/ETHBTC triangle, native daily bars, fail closed on frozen-label disagreement."""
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
def asset(pair, root, late):
 A={}; hashes={}; counts={}
 for yr in (2018,2019,2020,2021):
  p=Path(root if yr<2020 else late)/f"{yr}.json"; b=p.read_bytes()
  hashes[str(yr)]=hashlib.sha256(b).hexdigest()
  x=json.loads(b)["data"]; assert x["pair"]==pair
  times=[int(z["timestamp"]) for z in x["ohlc"]]
  assert times==sorted(set(times)) and all(date(yr)-d<=a<date(yr+1) and a%d==0 for a in times)
  counts[str(yr)]=sum(date(yr)<=a for a in times)
  for z in x["ohlc"]:
   if int(z["timestamp"]) < date(yr): continue
   o,h,l,c,v=[float(z[k]) for k in ("open","high","low","close","volume")]
   assert np.isfinite([o,h,l,c,v]).all() and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
   A[int(z["timestamp"])]=c
 return A,hashes,counts
ETH,eth_hash,eth_n=asset("ETH/USD",sys.argv[4],sys.argv[5])
ETHBTC,ethbtc_hash,ethbtc_n=asset("ETH/BTC",sys.argv[6],sys.argv[6])
def content(w):
 return np.r_[np.bincount(w,minlength=3),np.eye(3)[w[-1]]]
def pattern(w):
 return (sum(a!=b for a,b in zip(w,w[1:])),sum((0,1,-1)[(int(b)-int(a))%3] for a,b in zip(w,w[1:])))
from itertools import product
for w in product(range(3),repeat=4):
 p=(w[1],w[0],w[2],w[3])
 assert np.array_equal(content(w),content(p))
 n,f=pattern(w); assert pattern(w[::-1])==(n,-f)
t=np.array([v+d for v in sorted(ETHBTC) if date(2018)<=v+d<date(2022) and all(v-k*d in data and v-k*d in ETH and v-k*d in ETHBTC for k in range(1,20))])
tr=t<date(2020);dv=~tr
y=np.array([ETHBTC[k-d]>ETHBTC[k-2*d] for k in t]);xprev=np.array([ETHBTC[k-2*d]>ETHBTC[k-3*d] for k in t]);off=np.zeros(len(t))
def chart(origin):
 c=[origin-j*d for j in range(19,0,-1)]
 a=np.array([data[i][3] for i in c]); b=np.array([ETH[i] for i in c]);e=np.array([ETHBTC[i] for i in c])
 r=np.diff(np.log(np.stack([a,b,e],axis=1)),axis=0);w=np.argmax(abs(r[-4:])/np.maximum(1e-8,np.median(abs(r[:-4]),axis=0)),axis=1)
 return np.r_[content(w),r[-1,2],r[-4:,2].sum()],pattern(w),pattern(w[[1,0,2,3]])
S,F,D=(np.stack(v) for v in zip(*(chart(i-d) for i in t)))
def fit(X):
 x=StandardScaler().fit(X[tr]).transform(X)
 x=np.c_[np.ones(len(x)),x]; X=x[tr];Y=y[tr];o=off[tr]
 def score(w):
  l=o+X@w
  return (np.mean(np.logaddexp(0,l)-Y*l)+.0015*(w[1:]@w[1:]),
     X.T@(expit(l)-Y)/len(Y)+.003*np.r_[0,w[1:]])
 opt=minimize(score,np.zeros(x.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12})
 assert opt.success; return off[dv]+x[dv]@opt.x>0
q=y[dv];base=xprev[dv];days=(t[dv]-t[dv][0])//(7*d);n=int(days.max())+1
sample=np.random.default_rng(20219).integers(0,n,(2000,n))
def score(p,base=base):
 def ba(a):return 50*(np.mean(a[q])+np.mean(~a[~q]))
 change=p.astype(int)-base.astype(int)
 stats=np.array([np.bincount(days,weights=w,minlength=n) for w in [q,~q,change*q,-change*~q]])
 up,down,rup,rdown=stats[:,sample].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return {"ba":ba(p),"repairs":int(((p==q)&(base!=q)).sum()),"harms":int(((p!=q)&(base==q)).sum()),"lower95_vs_persist_pp":float(np.quantile(50*(rup/up+rdown/down),.05))}
pred={"persist":base,"static":fit(S),"ordered":fit(np.c_[S,F]),"permuted":fit(np.c_[S,D])}
res={k:score(a) for k,a in pred.items()}
pair={k:score(pred["ordered"],pred[k])["lower95_vs_persist_pp"] for k in ("static","permuted")}
print(json.dumps({"status":"scored on native ETH/BTC labels","synthetic_words":81,"train":int(tr.sum()),"dev":int(dv.sum()),"hashes":hashes,"pair_lower_order_pp":pair,"eth_hashes":eth_hash,"ethbtc_hashes":ethbtc_hash,"eth_rows":eth_n,"ethbtc_rows":ethbtc_n,"rows":res},indent=2))
