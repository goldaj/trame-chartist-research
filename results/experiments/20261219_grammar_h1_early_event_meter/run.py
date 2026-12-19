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
def edges(w,limit):
 if limit<=0:return []
 cuts=[];v=0.
 for j,x in enumerate(w,1):
  v+=abs(x)
  if v>=limit: cuts.append(j);v=0.
 return cuts
def token(w,e):
 if not e:return [1.,0.,0.]
 return [1-e[-1]/len(w),len(e)/len(w),np.sign(sum(w[(e[-2] if len(e)>1 else 0):e[-1]]))]
for w in product((-1,0,1),repeat=7):
 cut=edges(w,3)
 assert cut==sorted(set(cut))
 assert edges(tuple(-x for x in w),3)==cut
 assert np.array_equal(token(w,cut),np.asarray(token(tuple(-x for x in w),cut))*np.array([1,1,-1]))
 assert [x for x in edges(w+(-1,1),3) if x<=len(w)]==cut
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
 E.append(token(w,edges(w,3*thr)) if thr>0 else [0,0,0])
 F.append(token(w,[3,6,9,12]))
 P.append(token(w[j],edges(w[j],3*thr)) if thr>0 else [0,0,0])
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
a={"native":fit(np.array(W)),"events":fit(np.c_[W,E]),"fixed_clock":fit(np.c_[W,F]),"permuted":fit(np.c_[W,P])}; b=a["native"]
out={k:{"ba":ba(v),"repairs":int(((v==q)&(b!=q)).sum()),"harms":int(((v!=q)&(b==q)).sum()),"lower95_vs_native_pp":bound(v,b)} for k,v in a.items()}
print(json.dumps({"train":int(tr.sum()),"dev":int(de.sum()),"synthetic_words":2187,"hashes":H,"bank_sha256":bh,"rows":out,"pair_event_lower_pp":{k:bound(a["events"],a[k]) for k in ("native","fixed_clock","permuted")}},indent=2))
