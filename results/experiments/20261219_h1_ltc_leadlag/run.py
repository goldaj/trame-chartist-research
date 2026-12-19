"""Bounded H+1 on Bitstamp altcoin lead-lag; not a prospective or trading test."""
from pathlib import Path
import csv, io, json, zipfile, hashlib, sys, collections
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler

def date(d): return int(np.datetime64(d,"s").astype(int))
def load(folder,pair):
 A={}; hashes={}; counts={}
 for month,following in (("2019-08","2019-09"),("2019-09","2019-10"),("2019-11","2019-12"),("2019-12","2020-01")):
  p=Path(folder)/(month+".json")
  data=p.read_bytes()
  hashes[month]=hashlib.sha256(data).hexdigest()
  x=json.loads(data)["data"]; assert x["pair"]==pair
  count=0; last=-1
  for row in x["ohlc"]:
   k=int(row["timestamp"]); assert k%3600==0 and k>last; last=k
   assert date(month)-3600<=k<date(following)
   if k<date(month): continue
   assert k not in A
   o,h,l,c,v=[float(row[f]) for f in ("open","high","low","close","volume")]
   assert np.isfinite([o,h,l,c,v]).all() and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
   A[k]=(np.log(c/o),np.log(h/l),np.log1p(v),c);count+=1
  counts[month]=count
 return A,hashes,counts
A,alt_hash,alt_n=load(sys.argv[1],"LTC/USD")
B,native_hash,native_n=load(sys.argv[2],"BTC/USD")
p=Path(sys.argv[3]); bh=hashlib.sha256(p.read_bytes()).hexdigest()
assert bh=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(p,allow_pickle=False) as z:
 t=z["t"]; assert t.max()<date("2022-01-01")
 idx=np.array([i for i,v in enumerate(t) if date("2019-08-01")<=v-3600<date("2020-01-01") and all(int(v)-3600*k in A and int(v)-3600*k in B for k in (3,4,171,172)) and all(int(v)-3600*k in B for k in (1,2))])
 t=t[idx];y=z["y"][idx];cut=z["cut"][idx];prior=z["prior"][idx]
o=t-3600
assert np.all(np.diff(o)>0) and (o%3600==0).all()
assert np.all(o>=date("2019-08-01"))
assert np.all((o-7200)+3600<=o-3600)
assert np.array_equal(y,[B[int(v)-3600][3]>B[int(v)-7200][3] for v in t])
x=np.array([B[int(v)-7200][:3] for v in o])
def f(k):
 z=lambda x:A[x][0]-B[x][0]
 return [z(k),z(k)-z(k-3600)]
diff=np.array([f(int(v)-7200) for v in o])
old=np.array([f(int(v)-7200-604800) for v in o])
train=(o<date("2019-11-01"))&(t<date("2019-11-01"))
test=o>=date("2019-11-01")
def logit(q):
 q=np.clip(q,1e-6,1-1e-6); return np.log(q/(1-q))
offset=logit(cut)-logit(prior)
def fit(X):
 x=StandardScaler().fit(X[train]).transform(X)
 x=np.c_[np.ones(len(x)),x]; X=x[train];Y=y[train];o=offset[train]
 def assess(w):
  l=o+X@w
  return (np.mean(np.logaddexp(0,l)-Y*l)+.0015*(w[1:]@w[1:]),
     X.T@(expit(l)-Y)/len(Y)+.003*np.r_[0,w[1:]])
 opt=minimize(assess,np.zeros(x.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12})
 assert opt.success
 return offset[test]+x[test]@opt.x>0
q=y[test]; ref=cut[test]>prior[test]; utc_days=o[test]//86400; day=(utc_days-utc_days[0])//7; n=int(day.max())+1
sample=np.random.default_rng(7611).integers(0,n,(2000,n))
def ba(a): return 50*(np.mean(a[q])+np.mean(~a[~q]))
def bound(a,b):
 d=a.astype(int)-b.astype(int)
 stats=np.array([np.bincount(day,weights=w,minlength=n) for w in [q,~q,d*q,-d*~q]])
 up,down,rup,rdown=stats[:,sample].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return float(np.quantile(50*(rup/up+rdown/down),.05))
pred={"CUT":ref,"static":fit(x),"residual":fit(np.c_[x,diff]),"stale_week":fit(np.c_[x,old])}
results={k:{"ba":ba(a),"repairs":int(((a==q)&(ref!=q)).sum()),"harms":int(((a!=q)&(ref==q)).sum()),"overrides":int((a!=ref).sum()),"lower95_vs_CUT_pp":bound(a,ref)} for k,a in pred.items()}
print(json.dumps({"train":int(train.sum()),"test":int(test.sum()),"excluded_boundary":int((~train&~test).sum()),"results":results,"pair_lower_residual_vs_stale_pp":bound(pred["residual"],pred["stale_week"]),"pair_lower_residual_vs_static_pp":bound(pred["residual"],pred["static"]),"alt_hashes":alt_hash,"bank_sha256":bh,"native_hashes":native_hash,"alt_rows":alt_n,"native_rows":native_n},indent=2))
