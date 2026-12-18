"""Fixed quadratic-energy segmentation versus the clock and a permutation."""
from pathlib import Path
import csv, io, json, zipfile, hashlib, sys, collections
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler

def date(d): return int(np.datetime64(d,"s").astype(int))
expected={
 "2019-08":"367c5ece72129de80347c34bbd24e6f5f868711ce66b0a830c6945c4259e7d33",
 "2019-09":"6bed8bcf250caedf243cd890cdffd93b6266e7f3007a8bb7e6d13b95a15645f1"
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
   bins[s//3600*3600].append((s,*map(float,row[1:6])))
A={}; raw={}
for k,b in bins.items():
 if [v[0] for v in b]!=list(range(k,k+3600,60)): continue
 a=np.asarray(b)[:,1:]; assert np.isfinite(a).all() and (a[:,:4]>0).all() and (a[:,4]>=0).all()
 rv=np.log(a[:,3]/a[:,0]);raw[k]=rv
 A[k]=[rv.sum(),np.abs(rv).sum(),np.log1p(a[:,4].sum())]
assert len(A)>1300
p=Path(sys.argv[2]); bh=hashlib.sha256(p.read_bytes()).hexdigest()
assert bh=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(p,allow_pickle=False) as z:
 t=z["t"]; assert t.max()<date("2022-01-01")
 idx=np.array([i for i,v in enumerate(t) if date("2019-08-01")<=v<date("2019-10-01") and int(v)-10800 in A])
 t=t[idx];y=z["y"][idx];cut=z["cut"][idx];prior=z["prior"][idx]
o=t-3600
assert np.all(np.diff(o)>0) and (o%3600==0).all()
assert np.all(o>=date("2019-08-01"))
assert np.all((o-7200)+3600<=o-3600)
x=np.array([A[int(v)-7200] for v in o])
R=np.array([raw[int(v)-7200] for v in o])
train=(o<date("2019-09-01"))&(t<date("2019-09-01"))
test=o>=date("2019-09-01")
def events(z,limit):
 out=[];dur=0;energy=0.;signed=0.
 for j,u in enumerate(z):
  dur+=1; signed+=u; energy+=u*u
  if energy>=limit or dur==10:
   out.append((j+1,signed,dur));dur=0;energy=0.;signed=0.
 return out
fixture=np.r_[.49,.49,.1,.0,np.zeros(12),.51,.1]
f=events(fixture,.25)
for k in range(len(fixture)+1):
 assert events(fixture[:k],.25)==[a for a in f if a[0]<=k]
def descriptors(tokens):
 a=np.array(tokens);rs=a[:,1]
 return [len(a)/60,rs.mean(),rs.std(),(rs>0).mean(),rs[-1],a[:,2].mean()/60]
tau=float(np.median((R[train]**2).reshape(-1,5).sum(1))); assert tau>0
order=np.argsort(np.random.default_rng(5109).random(R.shape),axis=1)
permuted=np.take_along_axis(R,order,axis=1)
assert np.allclose((permuted**2).sum(1),(R**2).sum(1)) and np.allclose(permuted.sum(1),R.sum(1))
G=np.array([descriptors(events(a,tau)) for a in R])
P=np.array([descriptors(events(a,tau)) for a in permuted])
F=np.array([descriptors([(i*5+5,net,5) for i,net in enumerate(a.reshape(12,5).sum(1))]) for a in R])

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
q=y[test]; ref=cut[test]>prior[test]; utc_days=o[test]//86400; day=utc_days-utc_days[0]; n=int(day.max())+1
sample=np.random.default_rng(5110).integers(0,n,(2000,n))
def ba(a): return 50*(np.mean(a[q])+np.mean(~a[~q]))
def bound(a,b):
 d=a.astype(int)-b.astype(int)
 stats=np.array([np.bincount(day,weights=w,minlength=n) for w in [q,~q,d*q,-d*~q]])
 up,down,rup,rdown=stats[:,sample].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return float(np.quantile(50*(rup/up+rdown/down),.05))
pred={"CUT":ref,"base":fit(x),"fixed":fit(np.c_[x,F]),"energy":fit(np.c_[x,G]),"permutation":fit(np.c_[x,P])}
results={k:{"ba":ba(a),"repairs":int(((a==q)&(ref!=q)).sum()),"harms":int(((a!=q)&(ref==q)).sum()),"overrides":int((a!=ref).sum()),"lower95_vs_CUT_pp":bound(a,ref)} for k,a in pred.items()}
print(json.dumps({"train":int(train.sum()),"test":int(test.sum()),"excluded_boundary":int((~train&~test).sum()),"results":results,"lower_energy_vs_permutation_pp":bound(pred["energy"],pred["permutation"]),"train_threshold":tau,"mean_energy_tokens_dev":float(60*G[test,0].mean()),"hashes":expected|{"bank":bh}},indent=2))
