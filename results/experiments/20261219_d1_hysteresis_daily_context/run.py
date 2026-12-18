"""Daily hysteresis context; fail closed on native/frozen label disagreement."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler

def date(y): return int(np.datetime64(f"{y}-01-01","s").astype(int))
d=86400
data={}; hashes={}
for yr in (2017,2018,2019):
 p=Path(sys.argv[1])/f"{yr}.json"; b=p.read_bytes()
 hashes[str(yr)]=hashlib.sha256(b).hexdigest()
 x=json.loads(b)["data"]; assert x["pair"]=="BTC/USD"
 rows=x["ohlc"]; assert [int(r["timestamp"]) for r in rows]==list(range(date(yr),date(yr+1),d))
 for r in rows:
  val=np.array([float(r[k]) for k in ("open","high","low","close","volume")])
  o,h,l,c,v=val; assert np.isfinite(val).all() and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
  data[int(r["timestamp"])]=val
assert hashes["2019"]=="ab042e9d8c852655ec208635db78b672100a3f78df446b8f7de083bac519d9ef"
with np.load(Path(sys.argv[2]),allow_pickle=False) as z:
 hh=hashlib.sha256()
 for k in z.files:hh.update(k.encode());hh.update(z[k].tobytes())
 assert hh.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 ticks=z["t"]; assert ticks.max()<date(2022)
 idx=np.array([i for i,t in enumerate(ticks) if t<date(2020) and all(t-j*d in data for j in range(1,31))])
 t=ticks[idx]; y=z["y"][idx]; prior=z["prior"][idx]; twin=z["additive"][idx]
 q=np.array([data[i-d][3]>data[i-2*d][3] for i in t])
 tr=t<date(2019); dv=~tr
 mismatch=q!=y
 if mismatch.any():
  print(json.dumps({"status":"label gate failed","train":int(tr.sum()),"dev":int(dv.sum()),"train_mismatches":int((mismatch&tr).sum()),"dev_mismatches":int((mismatch&dv).sum()),"hashes":hashes,"bank_logical_sha256":hh.hexdigest()},indent=2))
  sys.exit(0)

def dynamic(sig):
 last=0; acc=0;n=0;out=[]
 for u in sig:
  acc+=int(u);n+=1
  sign=int(np.sign(acc)); bound=3 if sign!=0 and sign==last else 2
  if abs(acc)>=bound or n==5:
   out.append((acc,n)); last=sign;acc=0;n=0
 return out
def tok(feats):
 a=np.array(feats);net=a[:,0]
 return np.array([len(net)/20,net[-1],a[-1,1]/5,net.mean(),(net>0).mean(),(net<0).mean()])
assert dynamic([1,1,-1,-1,-1,0,0])==[(2,2),(-2,2)]
def parse(target_close):
 c=np.array([data[target_close-k*d][3] for k in range(23,2,-1)])
 assert len(c)==21
 logmoves=np.diff(np.log(c)); signs=np.where(logmoves>.003,1,np.where(logmoves<-.003,-1,0))
 st=[logmoves.sum(),np.abs(logmoves).sum(),np.abs(np.r_[0,np.cumsum(logmoves)]).mean()]
 return np.array(st),tok(dynamic(signs)),tok([(int(x),5) for x in signs.reshape(4,5).sum(1)])
S,A,F=(np.stack(x) for x in zip(*(parse(i) for i in t)))
OLD=np.stack([parse(i-7*d)[1] for i in t])
def logit(q):
 q=np.clip(q,1e-6,1-1e-6); return np.log(q/(1-q))
off=logit(twin)-logit(prior)
def fit(X):
 x=StandardScaler().fit(X[tr]).transform(X)
 x=np.c_[np.ones(len(x)),x]; X=x[tr];Y=y[tr];o=off[tr]
 def score(w):
  l=o+X@w
  return (np.mean(np.logaddexp(0,l)-Y*l)+.0015*(w[1:]@w[1:]),
     X.T@(expit(l)-Y)/len(Y)+.003*np.r_[0,w[1:]])
 opt=minimize(score,np.zeros(x.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12})
 assert opt.success; return off[dv]+x[dv]@opt.x>0
q=y[dv];base=twin[dv]>prior[dv];days=(t[dv]-t[dv][0])//(7*d);n=int(days.max())+1
sample=np.random.default_rng(19319).integers(0,n,(2000,n))
def score(p):
 def ba(a):return 50*(np.mean(a[q])+np.mean(~a[~q]))
 change=p.astype(int)-base.astype(int)
 stats=np.array([np.bincount(days,weights=w,minlength=n) for w in [q,~q,change*q,-change*~q]])
 up,down,rup,rdown=stats[:,sample].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return {"ba":ba(p),"repairs":int(((p==q)&(base!=q)).sum()),"harms":int(((p!=q)&(base==q)).sum()),"lower95_vs_TWIN_pp":float(np.quantile(50*(rup/up+rdown/down),.05))}
res={k:score(a) for k,a in {"TWIN":base,"static":fit(S),"adaptive":fit(np.c_[S,A]),"fixed":fit(np.c_[S,F]),"stale_week":fit(np.c_[S,OLD])}.items()}
print(json.dumps({"status":"scored after exact labels","train":int(tr.sum()),"dev":int(dv.sum()),"hashes":hashes,"bank_logical_sha256":hh.hexdigest(),"dev_mean_adaptive_tokens":float(20*A[dv,0].mean()),"dev_mean_fixed_tokens":float(20*F[dv,0].mean()),"rows":res},indent=2))
