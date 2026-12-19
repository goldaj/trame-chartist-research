"""ETH/XRP breadth, native daily bars, fail closed on frozen-label disagreement."""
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
XRP,xrp_hash,xrp_n=asset("XRP/USD",sys.argv[6],sys.argv[6])
def content(w):
 return np.r_[np.bincount(w,minlength=8),np.eye(8)[w[-1]]]
def pattern(w):
 x,y,z,t=map(int,w)
 return ((z^t).bit_count(),(x^z).bit_count(),int(x==z)+int(y==t),sum((a^b)==1 for a,b in zip(w,w[1:])))
from itertools import product
for w in product(range(8),repeat=4):
 p=(w[1],w[0],w[2],w[3])
 assert np.array_equal(content(w),content(p))
 assert pattern(w)==pattern(tuple(x^7 for x in w))
t=np.array([v+d for v in sorted(XRP) if date(2018)<=v+d<date(2022) and all(v-k*d in data and v-k*d in ETH and v-k*d in XRP for k in range(1,6))])
tr=t<date(2020);dv=~tr
y=np.array([XRP[k-d]>XRP[k-2*d] for k in t]);xprev=np.array([XRP[k-2*d]>XRP[k-3*d] for k in t]);off=np.zeros(len(t))
def chart(origin):
 c=[origin-j*d for j in (5,4,3,2,1)]
 p=np.array([np.log(XRP[i]) for i in c])
 a=np.array([data[i][3] for i in c]); b=np.array([ETH[i] for i in c])
 w=((np.diff(a)>0).astype(int)*4+(np.diff(b)>0).astype(int)*2+(np.diff(p)>0).astype(int))
 return np.r_[content(w),p[-1]-p[-2]],pattern(w),pattern(w[[1,0,2,3]])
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
print(json.dumps({"status":"scored on native XRP labels","synthetic_words":4096,"train":int(tr.sum()),"dev":int(dv.sum()),"hashes":hashes,"pair_lower_order_pp":pair,"eth_hashes":eth_hash,"xrp_hashes":xrp_hash,"eth_rows":eth_n,"xrp_rows":xrp_n,"rows":res},indent=2))
