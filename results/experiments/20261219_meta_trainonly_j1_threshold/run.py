"""Train-only calibration cut, native daily bars, fail closed on frozen-label disagreement."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler

def date(y): return int(np.datetime64(f"{y}-01-01","s").astype(int))
d=86400
data={}; hashes={}
for yr in (2017,2018,2019,2020,2021):
 p=Path(sys.argv[1] if yr<2020 else sys.argv[3])/f"{yr}.json"; b=p.read_bytes()
 hashes[str(yr)]=hashlib.sha256(b).hexdigest()
 x=json.loads(b)["data"]; assert x["pair"]=="BTC/USD"
 rows=x["ohlc"]; assert [int(r["timestamp"]) for r in rows]==list(range(date(yr),date(yr+1),d))
 for r in rows:
  val=np.array([float(r[k]) for k in ("open","high","low","close","volume")])
  o,h,l,c,v=val; assert np.isfinite(val).all() and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
  data[int(r["timestamp"])]=val
assert hashes["2019"]=="ab042e9d8c852655ec208635db78b672100a3f78df446b8f7de083bac519d9ef"
def asset(pair, root, late):
 A={}; hashes={}; counts={}
 for yr in (2018,2019,2020,2021):
  p=Path(root if yr<2020 else late)/f"{yr}.json"; b=p.read_bytes()
  hashes[str(yr)]=hashlib.sha256(b).hexdigest()
  x=json.loads(b)["data"]; assert x["pair"]==pair
  times=[int(z["timestamp"]) for z in x["ohlc"]]
  assert times==sorted(set(times)) and all(date(yr)-d<=a<date(yr+1) and a%d==0 for a in times)
  counts[str(yr)]=sum(date(yr)<=a for a in times)
  for z in x["ohlc"]:
   if int(z["timestamp"]) < date(yr): continue
   o,h,l,c,v=[float(z[k]) for k in ("open","high","low","close","volume")]
   assert np.isfinite([o,h,l,c,v]).all() and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
   A[int(z["timestamp"])]=c
 return A,hashes,counts
ETH,eth_hash,eth_n=asset("ETH/USD",sys.argv[4],sys.argv[5])
XRP,xrp_hash,xrp_n=asset("XRP/USD",sys.argv[6],sys.argv[6])
with np.load(Path(sys.argv[2]),allow_pickle=False) as z:
 hh=hashlib.sha256()
 for k in z.files:hh.update(k.encode());hh.update(z[k].tobytes())
 assert hh.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 ticks=z["t"]; assert ticks.max()<date(2022)
 idx=np.array([i for i,t in enumerate(ticks) if date(2018)<=t<date(2022) and all(t-j*d in data for j in (1,2,3,5,9,10,12)) and all(t-j*d in ETH and t-j*d in XRP for j in (2,3,9,10))])
 t=ticks[idx]; y=z["y"][idx]; prior=z["prior"][idx]; twin=z["additive"][idx]
 q=np.array([data[i-d][3]>data[i-2*d][3] for i in t])
 tr=t<date(2020); dv=~tr
 mismatch=q!=y
 if mismatch.any():
  print(json.dumps({"status":"label gate failed","train":int(tr.sum()),"dev":int(dv.sum()),"train_mismatches":int((mismatch&tr).sum()),"dev_mismatches":int((mismatch&dv).sum()),"hashes":hashes,"bank_logical_sha256":hh.hexdigest()},indent=2))
  sys.exit(0)

def chart(a):
  _,hi,lo,cc,_=data[a-d]
  return [np.log(cc/data[a-2*d][3]),np.log(cc/data[a-4*d][3]),np.log(hi/lo)]
def logit(q):
 q=np.clip(q,1e-6,1-1e-6); return np.log(q/(1-q))
margin=logit(twin)-logit(prior)
A=np.c_[np.array([chart(a-d) for a in t]),margin]
B=np.c_[np.array([chart(a-8*d) for a in t]),margin]
assert int(tr.sum())==720 and int(dv.sum())==731
tr=t<date(2019); ca=(t>=date(2019)) & (t<date(2020))
wanted=ca|dv
assert not (tr&wanted).any()
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import roc_auc_score
Y=y[tr]; wt=np.where(Y,.5/Y.mean(),.5/(~Y).mean())
def logfit(X):
 x=StandardScaler().fit(X[tr]).transform(X)
 x=np.c_[np.ones(len(x)),x]; X=x[tr]
 def fn(w):
  l=X@w
  return (np.mean(wt*(np.logaddexp(0,l)-Y*l))+.0015*(w[1:]@w[1:]),
     X.T@(wt*(expit(l)-Y))/len(Y)+.003*np.r_[0,w[1:]])
 opt=minimize(fn,np.zeros(x.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12});assert opt.success
 return expit(x[wanted]@opt.x)
def tree(X):
 f=DecisionTreeClassifier(max_depth=3,min_samples_leaf=40,random_state=20219).fit(X[tr],Y,sample_weight=wt)
 return f.predict_proba(X[wanted])[:,1],f.get_depth()
q=y[dv];base=twin[dv]>prior[dv]; weekly=(t[dv]-t[dv][0])//(7*d);n=int(weekly.max())+1
sample=np.random.default_rng(20219).integers(0,n,(2000,n))
def bound(a,b):
 change=a.astype(int)-b.astype(int)
 stats=np.array([np.bincount(weekly,weights=w,minlength=n) for w in [q,~q,change*q,-change*~q]])
 up,down,rup,rdown=stats[:,sample].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return float(np.quantile(50*(rup/up+rdown/down),.05))
def ba(y,p): return float(50*(p[y].mean()+(~p[~y]).mean()))
a,ad=tree(A)
po={"logistic":logfit(A),"tree":a}
cv=ca[wanted]; nxt=dv[wanted]; assert (cv^nxt).all()
out={}
for name,v in po.items():
 c=v[cv]; z=v[nxt]; cy=y[ca]
 ths=np.r_[.5,np.quantile(c,[.2,.3,.4,.5,.6,.7,.8])]
 best=min(ths,key=lambda t:(-ba(cy,c>t),abs(t-.5),t))
 p=z>best; plain=z>.5
 out[name]={"threshold":float(best),"cal_ba_fixed":ba(cy,c>.5),"cal_ba_selected":ba(cy,c>best),
            "dev_ba_fixed":ba(q,plain),"dev_ba_selected":ba(q,p),"auc":float(roc_auc_score(q,z)),
            "lower95_vs_TWIN_pp":bound(p,base),"lower95_vs_fixed_pp":bound(p,plain),
            "repairs":int(((p==q)&(base!=q)).sum()),"harms":int(((p!=q)&(base==q)).sum())}
print(json.dumps({"train":int(tr.sum()),"cal":int(ca.sum()),"dev":int(dv.sum()),"tree_depth":ad,
 "TWIN_ba":ba(q,base),"TWIN_auc":float(roc_auc_score(q,margin[dv])),"rows":out,"bank_sha256":hh.hexdigest(),
 "btc_hashes":hashes,"calendar_eth_hashes":eth_hash,"calendar_xrp_hashes":xrp_hash},indent=2))
