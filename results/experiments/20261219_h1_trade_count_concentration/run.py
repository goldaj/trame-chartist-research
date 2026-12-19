"""Bounded H+1 trade count pulse pilot; not a prospective or trading test."""
from pathlib import Path
import csv, io, json, zipfile, hashlib, sys, collections
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler

def date(d): return int(np.datetime64(d,"s").astype(int))
expected={
 "2019-08":"367c5ece72129de80347c34bbd24e6f5f868711ce66b0a830c6945c4259e7d33",
 "2019-09":"6bed8bcf250caedf243cd890cdffd93b6266e7f3007a8bb7e6d13b95a15645f1",
}
bins=collections.defaultdict(list)
for month, h in expected.items():
 p=Path(sys.argv[1])/f"BTCUSDT-1m-{month}.zip"; assert hashlib.sha256(p.read_bytes()).hexdigest()==h
 with zipfile.ZipFile(p) as z, z.open(p.stem+".csv") as f:
  for row in csv.reader(io.TextIOWrapper(f,encoding="utf-8",newline="")):
   ms=int(row[0]); end=int(row[6]); assert end-ms==59999
   assert int(np.datetime64(month,"ms").astype(int))<=ms<int((np.datetime64(month,"M")+1).astype("datetime64[ms]").astype(int))
   s=ms//1000; assert ms%60000==0
   # (open,high,low,close,base-asset volume), plus opening timestamp
   bins[s//3600*3600].append((s,*map(float,row[1:6]),int(row[8])))
def pulse(n):
 total=n.sum()
 if not total:return (0.,0.)
 return (np.sort(n)[-15:].sum()/total,(n[30:].sum()-n[:30].sum())/total)
for n in (np.zeros(60),np.arange(60),np.repeat([4,1],30)):
 c,s=pulse(n);d,t=pulse(n[::-1]);assert c==d and s==-t
A={}
for k,b in bins.items():
 if [v[0] for v in b]!=list(range(k,k+3600,60)): continue
 a=np.asarray(b)[:,1:]; assert np.isfinite(a).all() and (a[:,:4]>0).all() and (a[:,4:]>=0).all()
 A[k]=[np.log(a[-1,3]/a[0,0]),np.log(a[:,1].max()/a[:,2].min()),np.log1p(a[:,4].sum()),np.log1p(a[:,5].sum()),*pulse(a[:,5])]
B={}; native={}
for month in expected:
 b=(Path(sys.argv[2])/f"{month}.json").read_bytes()
 native[month]=hashlib.sha256(b).hexdigest()
 x=json.loads(b)["data"];assert x["pair"]=="BTC/USD"
 lo=date(month);hi=int((np.datetime64(month,"M")+1).astype("datetime64[s]").astype(int))
 for row in x["ohlc"]:
  t0=int(row["timestamp"]);assert lo-3600<=t0<hi
  if t0<lo:continue
  C=float(row["close"]);assert np.isfinite(C) and C>0 and t0+3600 not in B
  B[t0+3600]=C
assert all(600<=sum(str(np.datetime64(k,"s"))[:7]==m for k in A)<=744 for m in expected)
p=Path(sys.argv[3]); bh=hashlib.sha256(p.read_bytes()).hexdigest()
assert bh=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(p,allow_pickle=False) as z:
 t=z["t"]; assert t.max()<date("2022-01-01")
 idx=np.array([i for i,v in enumerate(t) if date("2019-08-01")<=v-3600<date("2019-10-01") and int(v)-10800 in A and int(v)-10800-604800 in A and int(v) in B and int(v)-3600 in B])
 t=t[idx];y=z["y"][idx];cut=z["cut"][idx];prior=z["prior"][idx]
assert np.array_equal(y,[B[int(v)]>B[int(v)-3600] for v in t])
o=t-3600
assert np.all(np.diff(o)>0) and (o%3600==0).all()
assert np.all(o>=date("2019-08-01"))
assert np.all((o-7200)+3600<=o-3600)
x=np.array([A[int(v)-7200] for v in o])
old=np.array([A[int(v)-7200-604800] for v in o])
train=(o<date("2019-09-01"))&(t<date("2019-09-01"))
test=o>=date("2019-09-01")
def logit(q):
 q=np.clip(q,1e-6,1-1e-6); return np.log(q/(1-q))
offset=logit(cut)-logit(prior)
def fit(X):
 x=StandardScaler().fit(X[train]).transform(X)
 x=np.c_[np.ones(len(x)),x]; X=x[train];Y=y[train];o=offset[train]
 def assess(w):
  l=o+X@w
  wt=np.where(Y,.5/Y.mean(),.5/(~Y).mean())
  return (np.mean(wt*(np.logaddexp(0,l)-Y*l))+.0015*(w[1:]@w[1:]),
     X.T@(wt*(expit(l)-Y))/len(Y)+.003*np.r_[0,w[1:]])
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
pred={"CUT":ref,"static":fit(x[:,:4]),"count_pulse":fit(x),"stale_week":fit(np.c_[x[:,:4],old[:,4:]])}
results={k:{"ba":ba(a),"repairs":int(((a==q)&(ref!=q)).sum()),"harms":int(((a!=q)&(ref==q)).sum()),"overrides":int((a!=ref).sum()),"lower95_vs_CUT_pp":bound(a,ref)} for k,a in pred.items()}
print(json.dumps({"train":int(train.sum()),"test":int(test.sum()),"excluded_boundary":int((~train&~test).sum()),"results":results,"pair_lower_pulse_vs_stale_pp":bound(pred["count_pulse"],pred["stale_week"]),"pair_lower_pulse_vs_static_pp":bound(pred["count_pulse"],pred["static"]),"hashes":expected|{"bank":bh},"native":native},indent=2))