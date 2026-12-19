import hashlib, json, sys
from pathlib import Path
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

D=86400
def start(y): return int(np.datetime64(f"{y}-01-01","s").astype(int))
def load(pair,a,b):
 out={}; hashes={}
 for yr in (2018,2019,2020,2021):
  data=(Path(a if yr<2020 else b)/f"{yr}.json").read_bytes()
  hashes[str(yr)]=hashlib.sha256(data).hexdigest()
  obj=json.loads(data)["data"]
  assert obj["pair"]==pair
  prev=0
  for x in obj["ohlc"]:
   t=int(x["timestamp"])
   assert t%D==0 and start(yr)-D<=t<start(yr+1) and prev<t
   prev=t
   if t<start(yr):continue
   o,h,l,c=map(lambda k:float(x[k]),("open","high","low","close"))
   assert np.isfinite([o,h,l,c]).all() and 0<l<=min(o,c)<=max(o,c)<=h and t not in out
   out[t]=(h,l,c)
 return out,hashes
B,bhash=load("BTC/USD",sys.argv[1],sys.argv[2])
L,lhash=load("LTC/USD",sys.argv[3],sys.argv[3])
with np.load(sys.argv[4],allow_pickle=False) as z:
 hh=hashlib.sha256()
 for k in z.files:hh.update(k.encode()); hh.update(z[k].tobytes())
 assert hh.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 ticks=z["t"];assert ticks.max()<start(2022)
 i=np.array([i for i,t in enumerate(ticks) if start(2018)<=t and all(t-j*D in X for X in (B,L) for j in (1,2,3,4,10,11))])
 t=ticks[i];prior=z["prior"][i];prob=z["additive"][i];y=z["y"][i];twin=prob>prior
assert np.array_equal(y,[B[l-D][2]>B[l-2*D][2] for l in t])
def logit(q):
 u=np.clip(q,1e-6,1-1e-6); return np.log(u/(1-u))
def relative(k):
 return np.log(L[k][2]/L[k-D][2])-np.log(B[k][2]/B[k-D][2])
margin=logit(prob)-logit(prior)
A=np.c_[margin,[relative(l-3*D) for l in t],[relative(l-10*D) for l in t]]
train=t<start(2020);tr=train & (~twin);de=~train
ref=twin[de];goal=int(train.sum())//20
def fit(X):
 pp=StandardScaler().fit(X[tr]); x=pp.transform(X)
 f=LogisticRegression(C=1.,max_iter=1000,class_weight="balanced",random_state=20219).fit(x[tr],y[tr])
 rank=np.sort(f.predict_proba(x[tr])[:,1]);cut=rank[-goal-1]
 decision=f.predict_proba(x[de])[:,1]>cut
 return ref|decision
week=(t[de]-t[de][0])//(7*D); n=int(week.max())+1
ix=np.random.default_rng(20219).integers(0,n,(2000,n))
def res(a,b):
 q=y[de];delta=a.astype(int)-b.astype(int)
 stats=np.array([np.bincount(week,weights=w,minlength=n) for w in [q,~q,delta*q,-delta*~q]])
 up,down,rup,rdown=stats[:,ix].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 repairs=int(((a==q)&(b!=q)).sum());harms=int(((a!=q)&(b==q)).sum())
 return {"BA":float(50*(a[q].mean()+(~a[~q]).mean())),
 "lower95_pp":float(np.quantile(50*(rup/up+rdown/down),.05)),
 "repairs":repairs,"harms":harms,"precision":repairs/(repairs+harms) if repairs+harms else None}
refit=fit(A[:,:1]);fresh=fit(A[:,:2]);stale=fit(A[:,[0,2]])
print(json.dumps({"train":int(train.sum()),"train_budget":goal,"dev":int(de.sum()),"rows":{k:res(a,ref)
 for k,a in {"TWIN":ref,"reference_margin":refit,"LTC":fresh,"stale_week":stale}.items()},
 "LTC_vs_margin":res(fresh,refit),"LTC_vs_stale":res(fresh,stale),"btc_hash":bhash,"ltc_hash":lhash,"bank_sha256":hh.hexdigest()},indent=2))
