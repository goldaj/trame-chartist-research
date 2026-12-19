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
def features(a):
 v=np.sign(a[np.abs(a)>1e-12])
 if not len(v):return (0,0.)
 return (int((v[1:]!=v[:-1]).sum()),float(v.mean()))
def chord(w):
 a=np.asarray(w,dtype=float); j=np.arange(1,len(a))/len(a)
 return features(np.cumsum(a)[:-1]-j*a.sum())
for seq in product((-1,0,1),repeat=7):
 a=np.array(seq); x,y=chord(a)
 assert chord(-a)==(x,-y) and chord(a[::-1])==(x,-y) and chord(a+2)==(x,y)
C={};H={}
for m in range(1,7):
 month=f"2018-{m:02}"
 start=dt(month);stop=int((np.datetime64(month,"M")+1).astype("datetime64[s]").astype(int))
 raw=(Path(sys.argv[1])/(month+".json")).read_bytes();H[month]=hashlib.sha256(raw).hexdigest()
 x=json.loads(raw)["data"];assert x["pair"]=="BTC/USD"
 stamps=[int(row["timestamp"]) for row in x["ohlc"]];assert stamps==list(range(start,stop,h))
 for row in x["ohlc"]:
  t=int(row["timestamp"])+h;c=Decimal(row["close"])
  assert c.is_finite() and c>0 and t not in C;C[t]=c
bank=Path(sys.argv[2]); bh=hashlib.sha256(bank.read_bytes()).hexdigest()
assert bh=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(bank,allow_pickle=False) as z:
 t=z["t"]; assert t.max()<dt("2022-01-01")
 i=np.array([i for i,l in enumerate(t) if dt("2018-01-01")<=l<dt("2018-07-01") and all(l-j*h in C for j in range(26))])
 t=t[i]; y=z["y"][i]
assert np.array_equal(y,[C[j]>C[j-h] for j in t])
tr=t<dt("2018-04-01");de=~tr
W=[]; E=[]; F=[]; P=[]
j=np.array([0,6,1,7,2,8,3,9,4,10,5,11])
for t0 in t-h:
 r=np.diff(np.log([float(C[t0-k*h]) for k in range(24,-1,-1)]));w=r[12:];thr=float(np.median(abs(r[:12])))
 W.append([w.sum(),w[-1],abs(w).sum(),(w>0).sum(),thr])
 E.append(chord(w))
 F.append(features(w.reshape(4,3).sum(1)))
 P.append(chord(w[j]))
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
a={"native":fit(np.array(W)),"chord":fit(np.c_[W,E]),"fixed_blocks":fit(np.c_[W,F]),"permuted":fit(np.c_[W,P])}; b=a["native"]
out={k:{"ba":ba(v),"repairs":int(((v==q)&(b!=q)).sum()),"harms":int(((v!=q)&(b==q)).sum()),"lower95_vs_native_pp":bound(v,b)} for k,v in a.items()}
print(json.dumps({"train":int(tr.sum()),"dev":int(de.sum()),"synthetic_words":2187,"hashes":H,"bank_sha256":bh,"rows":out,"pair_chord_lower_pp":{k:bound(a["chord"],a[k]) for k in ("native","fixed_blocks","permuted")}},indent=2))
