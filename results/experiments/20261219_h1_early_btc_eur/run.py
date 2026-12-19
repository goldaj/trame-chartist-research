from decimal import Decimal
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler
from itertools import product
import sys,json,hashlib
h=3600
def dt(s):return int(np.datetime64(s,"s").astype(int))
def load(folder,pair):
 C={};H={}
 for m in range(1,7):
  month=f"2018-{m:02}"
  start=dt(month);stop=int((np.datetime64(month,"M")+1).astype("datetime64[s]").astype(int))
  raw=(Path(folder)/(month+".json")).read_bytes();H[month]=hashlib.sha256(raw).hexdigest()
  x=json.loads(raw)["data"];assert x["pair"]==pair
  stamps=[int(row["timestamp"]) for row in x["ohlc"]]
  assert stamps==sorted(set(stamps)) and all(start<=s<stop and s%h==0 for s in stamps)
  for row in x["ohlc"]:
   t=int(row["timestamp"])+h
   o,hi,lo,c,v=[Decimal(row[k]) for k in ("open","high","low","close","volume")]
   assert all(q.is_finite() for q in (o,hi,lo,c,v)) and 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0 and t not in C
   C[t]=[o,hi,lo,c,v]
 return C,H
C,H=load(sys.argv[1],"BTC/USD"); Q,G=load(sys.argv[3],"BTC/EUR")
bank=Path(sys.argv[2]); bh=hashlib.sha256(bank.read_bytes()).hexdigest()
assert bh=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(bank,allow_pickle=False) as z:
 t=z["t"]; assert t.max()<dt("2022-01-01")
 i=np.array([i for i,l in enumerate(t) if dt("2018-01-01")<=l<dt("2018-07-01") and all(l-j*h in C for j in (0,1,2,170)) and all(l-j*h in Q for j in (2,170))])
 t=t[i]; y=z["y"][i]
assert np.array_equal(y,[C[j][3]>C[j-h][3] for j in t])
tr=t<dt("2018-04-01");de=~tr
W=[];E=[];F=[]
def gap(k):
 return np.log(float(Q[k][3]/Q[k][0]))-np.log(float(C[k][3]/C[k][0]))
for t0 in t-h:
 k=t0-h; o,hi,lo,c,v=C[k]
 W.append([np.log(float(c/o)),np.log(float(hi/lo)),np.log1p(float(v))])
 g=gap(k); j=gap(k-168*h)
 E.append([g,abs(g)]);F.append([j,abs(j)])
def fit(A):
 A=StandardScaler().fit(A[tr]).transform(A)
 X=np.c_[np.ones(len(A)),A];Z=X[tr];Y=y[tr]
 def fn(w):
  l=Z@w
  return (np.mean(np.logaddexp(0,l)-Y*l)+.0015*(w[1:]@w[1:]),Z.T@(expit(l)-Y)/len(Y)+.003*np.r_[0,w[1:]])
 opt=minimize(fn,np.zeros(X.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12});assert opt.success
 return X[de]@opt.x>0
q=y[de]; day=(t[de]-t[de][0])//604800;n=int(day.max())+1
ix=np.random.default_rng(7611).integers(0,n,(2000,n))
def ba(a):return float(50*(a[q].mean()+(~a[~q]).mean()))
def bound(a,b):
 d=a.astype(int)-b.astype(int)
 stats=np.array([np.bincount(day,weights=w,minlength=n) for w in [q,~q,d*q,-d*~q]])
 up,down,rup,rdown=stats[:,ix].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return float(np.quantile(50*(rup/up+rdown/down),.05))
a={"native":fit(np.array(W)),"euro":fit(np.c_[W,E]),"stale_week":fit(np.c_[W,F])}; b=a["native"]
out={k:{"ba":ba(v),"repairs":int(((v==q)&(b!=q)).sum()),"harms":int(((v!=q)&(b==q)).sum()),"lower95_vs_native_pp":bound(v,b)} for k,v in a.items()}
print(json.dumps({"train":int(tr.sum()),"dev":int(de.sum()),"euro_hours":len(Q),"eur_hashes":G,"hashes":H,"bank_sha256":bh,"rows":out,"pair_euro_lower_pp":{k:bound(a["euro"],a[k]) for k in ("native","stale_week")}},indent=2))
