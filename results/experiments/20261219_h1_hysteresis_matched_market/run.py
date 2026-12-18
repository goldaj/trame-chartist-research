"""Fixed-vs-dynamic hysteresis token study on the exact matched venue panel."""
from pathlib import Path
import csv, io, json, zipfile, hashlib, sys, collections
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler

def date(d): return int(np.datetime64(d,"s").astype(int))
expected={
 "2019-11":"6a896c7a603a2c8deb12233e53c3f8fbc2676b8c0b7b85fcf53a3b57fad021d7",
 "2019-12":"bb30eef0f17336dccac395b3ff60df077160548485a3230c6fe62387f48fc79a"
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
def encode(return_log):
 return np.where(return_log>0.00015,1,np.where(return_log< -0.00015,-1,0))
def breakout_tokens(a):
 last=0; acc=0; elapsed=0; out=[]
 for signal in a:
  acc+=int(signal); elapsed+=1
  sign=int(np.sign(acc)); barrier=sign!=0 and abs(acc)>=(3 if last==sign else 2)
  if barrier or elapsed==5:
   out.append(acc); last=sign;acc=0;elapsed=0
 return out
def token_features(a):
 vals=np.asarray(a); assert len(vals)>0
 return [vals.mean(),vals.std(),(vals>0).mean(),(vals<0).mean(),len(vals)/60,vals[-1]]
assert breakout_tokens(np.array([1,1,-1,-1,-1,0,0]))==[2,-2]
assert breakout_tokens(np.array([-1,-1,-1,-1,-1,0,0]))==[-2,-3]
A={}; dyn={}; fixed={}
for k,b in bins.items():
 if [v[0] for v in b]!=list(range(k,k+3600,60)): continue
 a=np.asarray(b)[:,1:]; assert np.isfinite(a).all() and (a[:,:4]>0).all() and (a[:,4]>=0).all()
 A[k]=[np.log(a[-1,3]/a[0,0]),np.log(a[:,1].max()/a[:,2].min()),np.log1p(a[:,4].sum())]
 signs=encode(np.log(a[:,3]/a[:,0])); dyn[k]=token_features(breakout_tokens(signs)); fixed[k]=token_features(signs.reshape(12,5).sum(1))
assert len(A)==1458
p=Path(sys.argv[2]); bh=hashlib.sha256(p.read_bytes()).hexdigest()
assert bh=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(p,allow_pickle=False) as z:
 t=z["t"]; assert t.max()<date("2022-01-01")
 idx=np.array([i for i,v in enumerate(t) if date("2019-11-01")<=v<date("2020-01-01") and int(v)-10800 in A and int(v)-10800-604800 in A])
 t=t[idx];y=z["y"][idx];cut=z["cut"][idx];prior=z["prior"][idx]
o=t-3600
assert np.all(np.diff(o)>0) and (o%3600==0).all()
assert np.all(o>=date("2019-11-01"))
assert np.all((o-7200)+3600<=o-3600)
x=np.array([A[int(v)-7200] for v in o])
AD=np.array([dyn[int(v)-7200] for v in o]); FI=np.array([fixed[int(v)-7200] for v in o]); OLD=np.array([dyn[int(v)-7200-604800] for v in o])
train=(o<date("2019-12-01"))&(t<date("2019-12-01"))
test=o>=date("2019-12-01")
assert int(train.sum())==539 and int(test.sum())==741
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
sample=np.random.default_rng(7611).integers(0,n,(2000,n))
def ba(a): return 50*(np.mean(a[q])+np.mean(~a[~q]))
def bound(a,b):
 d=a.astype(int)-b.astype(int)
 stats=np.array([np.bincount(day,weights=w,minlength=n) for w in [q,~q,d*q,-d*~q]])
 up,down,rup,rdown=stats[:,sample].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return float(np.quantile(50*(rup/up+rdown/down),.05))
pred={"CUT":ref,"base":fit(x),"adaptive":fit(np.c_[x,AD]),"fixed":fit(np.c_[x,FI]),"stale_week":fit(np.c_[x,OLD])}
results={k:{"ba":ba(a),"repairs":int(((a==q)&(ref!=q)).sum()),"harms":int(((a!=q)&(ref==q)).sum()),"overrides":int((a!=ref).sum()),"lower95_vs_CUT_pp":bound(a,ref)} for k,a in pred.items()}
print(json.dumps({"train":int(train.sum()),"test":int(test.sum()),"excluded_boundary":int((~train&~test).sum()),"results":results,"pair_lower_adaptive_vs_stale_pp":bound(pred["adaptive"],pred["stale_week"]),"pair_lower_adaptive_vs_fixed_pp":bound(pred["adaptive"],pred["fixed"]),"dev_mean_adaptive_tokens":float(60*AD[test,4].mean()),"dev_mean_fixed_tokens":float(60*FI[test,4].mean()),"hashes":expected|{"bank":bh}},indent=2))
