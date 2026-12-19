"""Bounded H+1 paired venue residual; not a prospective or trading test."""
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
 "2019-11":"6a896c7a603a2c8deb12233e53c3f8fbc2676b8c0b7b85fcf53a3b57fad021d7",
 "2019-12":"bb30eef0f17336dccac395b3ff60df077160548485a3230c6fe62387f48fc79a"
}
bins=collections.defaultdict(list)
for month, h in expected.items():
 p=Path(sys.argv[1] if month<"2019-10" else sys.argv[2])/f"BTCUSDT-1m-{month}.zip"; assert hashlib.sha256(p.read_bytes()).hexdigest()==h
 with zipfile.ZipFile(p) as z, z.open(p.stem+".csv") as f:
  for row in csv.reader(io.TextIOWrapper(f,encoding="utf-8",newline="")):
   ms=int(row[0]); end=int(row[6]); assert end-ms==59999
   assert int(np.datetime64(month,"ms").astype(int))<=ms<int((np.datetime64(month,"M")+1).astype("datetime64[ms]").astype(int))
   s=ms//1000; assert ms%60000==0
   # (open,high,low,close,base-asset volume), plus opening timestamp
   bins[s//3600*3600].append((s,*map(float,row[1:6]),float(row[9])))
A={}
for k,b in bins.items():
 if [v[0] for v in b]!=list(range(k,k+3600,60)): continue
 a=np.asarray(b)[:,1:]; assert np.isfinite(a).all() and (a[:,:4]>0).all() and (a[:,4]>=0).all()
 assert ((a[:,5]>=0)&(a[:,5]<=a[:,4])).all()
 def f(b):
  v=b[:,4].sum(); return (2*b[:,5].sum()-v)/v if v else 0.
 A[k]=[np.log(a[-1,3]/a[0,0]),np.log(a[:,1].max()/a[:,2].min()),np.log1p(a[:,4].sum()),f(a),f(a[-15:])-f(a[:-15])]
assert all(600<=sum(str(np.datetime64(k,"s"))[:7]==m for k in A)<=744 for m in expected)
B={}; native_hash={}
for month in expected:
 p=Path(sys.argv[4])/(month+".json")
 data=p.read_bytes()
 native_hash[month]=hashlib.sha256(data).hexdigest()
 x=json.loads(data)["data"]; assert x["pair"]=="BTC/USD"
 for row in x["ohlc"]:
  k=int(row["timestamp"]); assert k%3600==0 and str(np.datetime64(k,"s"))[:7]==month and k not in B
  o,h,l,c,v=[float(row[k]) for k in ("open","high","low","close","volume")]
  assert np.isfinite([o,h,l,c,v]).all() and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
  B[k]=(np.log(c/o),np.log(h/l),np.log1p(v),c)
p=Path(sys.argv[3]); bh=hashlib.sha256(p.read_bytes()).hexdigest()
assert bh=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(p,allow_pickle=False) as z:
 t=z["t"]; assert t.max()<date("2022-01-01")
 idx=np.array([i for i,v in enumerate(t) if date("2019-08-01")<=v-3600<date("2020-01-01") and int(v)-10800 in A and int(v)-10800-604800 in A and all(int(v)-3600*k in B for k in (1,2,3,171))])
 t=t[idx];y=z["y"][idx];cut=z["cut"][idx];prior=z["prior"][idx]
o=t-3600
assert np.all(np.diff(o)>0) and (o%3600==0).all()
assert np.all(o>=date("2019-08-01"))
assert np.all((o-7200)+3600<=o-3600)
assert np.array_equal(y,[B[int(v)-3600][3]>B[int(v)-7200][3] for v in t])
x=np.array([B[int(v)-7200][:3] for v in o])
diff=np.array([A[int(v)-7200][0]-B[int(v)-7200][0] for v in o])
old=np.array([A[int(v)-7200-604800][0]-B[int(v)-7200-604800][0] for v in o])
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
print(json.dumps({"train":int(train.sum()),"test":int(test.sum()),"excluded_boundary":int((~train&~test).sum()),"results":results,"pair_lower_residual_vs_stale_pp":bound(pred["residual"],pred["stale_week"]),"pair_lower_residual_vs_static_pp":bound(pred["residual"],pred["static"]),"hashes":expected|{"bank":bh},"native_hashes":native_hash},indent=2))
