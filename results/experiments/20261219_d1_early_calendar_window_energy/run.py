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
C={};H={}
for m in range(1,7):
 month=f"2018-{m:02}"
 start=dt(month);stop=int((np.datetime64(month,"M")+1).astype("datetime64[s]").astype(int))
 raw=(Path(sys.argv[1])/(month+".json")).read_bytes();H[month]=hashlib.sha256(raw).hexdigest()
 x=json.loads(raw)["data"];assert x["pair"]=="BTC/USD"
 stamps=[int(row["timestamp"]) for row in x["ohlc"]];assert stamps==list(range(start,stop,h))
 for row in x["ohlc"]:
  t=int(row["timestamp"])+h
  o,hi,lo,c,v=[Decimal(row[k]) for k in ("open","high","low","close","volume")]
  assert all(q.is_finite() for q in (o,hi,lo,c,v)) and 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0 and t not in C
  C[t]=[o,hi,lo,c,v]
from zoneinfo import ZoneInfo
from datetime import datetime,UTC
d=86400
daily=json.loads(Path(sys.argv[2]).read_bytes())["data"];assert daily["pair"]=="BTC/USD"
D={int(z["timestamp"])+d:Decimal(z["close"]) for z in daily["ohlc"] if dt("2018-01-01")<=int(z["timestamp"])<dt("2018-07-01")}
assert len(D)==181
bank=Path(sys.argv[3])
with np.load(bank,allow_pickle=False) as z:
 hh=hashlib.sha256()
 for k in z.files:hh.update(k.encode());hh.update(z[k].tobytes())
 assert hh.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 ticks=z["t"];assert ticks.max()<dt("2022-01-01")
 I=[i for i,v in enumerate(ticks) if dt("2018-01-01")<=v<dt("2018-07-01") and all(v-k*d in D for k in (0,1)) and all(v-d-j*h in C for j in range(24))]
 t=ticks[I];y=z["y"][I]
assert np.array_equal(y,[D[v]>D[v-d] for v in t])
bad=sum((D[v]>D[v-d])!=(C[v][3]>C[v-d][3]) for v in t)
if bad:
 print(json.dumps({"status":"label gate failed","cohort":len(t),"mismatches":bad,"intraday_sha256":H},indent=2));sys.exit(0)
tr=t<dt("2018-04-01");de=~tr
W=[];E=[];F=[];N=[]
for a in t-d:
 end=np.arange(a-23*h,a+h,h)
 r=np.array([np.log(float(C[t][3]/C[t][0])) for t in end]);v=r*r
 weekend=datetime.fromtimestamp(int(a-d),UTC).weekday()>=5
 us=[10<=datetime.fromtimestamp(int(e-h),UTC).astimezone(ZoneInfo("America/New_York")).hour<16 for e in end]
 fixed=[15<=datetime.fromtimestamp(int(e-h),UTC).hour<21 for e in end]
 assert sum(us)==sum(fixed)==6
 w=v.sum();p=float(v[us].sum()/w) if w and not weekend else 0.;q=float(v[fixed].sum()/w) if w and not weekend else 0.
 W.append([r.sum(),w,weekend]); E.append(p-q); F.append(q); N.append(p)
def fit(A):
 A=StandardScaler().fit(A[tr]).transform(A)
 X=np.c_[np.ones(len(A)),A];Z=X[tr];Y=y[tr]
 def fn(w):
  l=Z@w
  return (np.mean(np.logaddexp(0,l)-Y*l)+.0015*(w[1:]@w[1:]),Z.T@(expit(l)-Y)/len(Y)+.003*np.r_[0,w[1:]])
 opt=minimize(fn,np.zeros(X.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12});assert opt.success
 return X[de]@opt.x>0
q=y[de]; day=(t[de]-t[de][0])//604800;n=int(day.max())+1
ix=np.random.default_rng(20219).integers(0,n,(2000,n))
def ba(a):return float(50*(a[q].mean()+(~a[~q]).mean()))
def bound(a,b):
 d=a.astype(int)-b.astype(int)
 stats=np.array([np.bincount(day,weights=w,minlength=n) for w in [q,~q,d*q,-d*~q]])
 up,down,rup,rdown=stats[:,ix].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return float(np.quantile(50*(rup/up+rdown/down),.05))
a={"native":fit(np.array(W)),"contrast":fit(np.c_[W,E]),"fixed_utc":fit(np.c_[W,F]),"new_york":fit(np.c_[W,N])}; b=a["native"]
out={k:{"ba":ba(v),"repairs":int(((v==q)&(b!=q)).sum()),"harms":int(((v!=q)&(b==q)).sum()),"lower95_vs_native_pp":bound(v,b)} for k,v in a.items()}
print(json.dumps({"train":int(tr.sum()),"dev":int(de.sum()),"hashes":H,"daily_sha256":hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest(),"bank_sha256":hh.hexdigest(),"rows":out,"pair_contrast_lower_pp":{k:bound(a["contrast"],a[k]) for k in ("native","fixed_utc","new_york")}},indent=2))
