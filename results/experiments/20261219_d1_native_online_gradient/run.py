"""Causal online-gradient native baseline, native daily bars, fail closed on frozen-label disagreement."""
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
LTC={}; hashes_ltc={}; counts_ltc={}
for yr in (2018,2019,2020,2021):
 p=Path(sys.argv[4])/f"{yr}.json"; b=p.read_bytes()
 hashes_ltc[str(yr)]=hashlib.sha256(b).hexdigest()
 x=json.loads(b)["data"]; assert x["pair"]=="LTC/USD"
 times=[int(z["timestamp"]) for z in x["ohlc"]]
 assert times==sorted(set(times)) and all(date(yr)-d<=a<date(yr+1) and a%d==0 for a in times)
 counts_ltc[str(yr)]=sum(date(yr)<=a for a in times)
 for z in x["ohlc"]:
  if int(z["timestamp"]) < date(yr): continue
  o,h,l,c,v=[float(z[k]) for k in ("open","high","low","close","volume")]
  assert np.isfinite([o,h,l,c,v]).all() and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
  LTC[int(z["timestamp"])]=c
with np.load(Path(sys.argv[2]),allow_pickle=False) as z:
 hh=hashlib.sha256()
 for k in z.files:hh.update(k.encode());hh.update(z[k].tobytes())
 assert hh.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 ticks=z["t"]; assert ticks.max()<date(2022)
 idx=np.array([i for i,t in enumerate(ticks) if date(2018)<=t<date(2022) and all(t-j*d in data for j in (1,2,3,5,9,10,12)) and all(t-j*d in LTC for j in (2,3,5,9,10,12))])
 t=ticks[idx]; y=z["y"][idx]; prior=z["prior"][idx]; twin=z["additive"][idx]
 q=np.array([data[i-d][3]>data[i-2*d][3] for i in t])
 tr=t<date(2020); dv=~tr
 mismatch=q!=y
 if mismatch.any():
  print(json.dumps({"status":"label gate failed","train":int(tr.sum()),"dev":int(dv.sum()),"train_mismatches":int((mismatch&tr).sum()),"dev_mismatches":int((mismatch&dv).sum()),"hashes":hashes,"bank_logical_sha256":hh.hexdigest()},indent=2))
  sys.exit(0)

def chart(origin):
 o,hi,lo,cc,v=data[origin-d]
 return [np.log(cc/data[origin-2*d][3]),np.log(cc/data[origin-4*d][3]),np.log(hi/lo)]
S=np.array([chart(i-d) for i in t])
def logit(q):
 q=np.clip(q,1e-6,1-1e-6); return np.log(q/(1-q))
off=logit(twin)-logit(prior)
X=np.c_[np.ones(len(S)),StandardScaler().fit(S[tr]).transform(S)]
Z=X[tr]; R=y[tr]; F=off[tr]
def assess(w):
 z=F+Z@w
 return (np.mean(np.logaddexp(0,z)-R*z)+.0015*(w[1:]@w[1:]),
         Z.T@(expit(z)-R)/len(R)+.003*np.r_[0,w[1:]])
opt=minimize(assess,np.zeros(X.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12})
assert opt.success and int(tr.sum())==718 and int(dv.sum())==731
labels=y[dv];close=t[dv];z=X[dv];o=off[dv]
assert np.all(np.diff(close)==d)
def online(labels,delay):
 ans=[]; state=opt.x.copy(); seen=0
 for i,t0 in enumerate(close-d):
  while seen<len(close) and close[seen]<t0-delay*d:
   assert seen<i
   g=(expit(o[seen]+z[seen]@state)-labels[seen])*z[seen]+.003*np.r_[0,state[1:]]
   state-=.01*g;seen+=1
  ans.append(o[i]+z[i]@state)
 return np.array(ans)
frozen=o+z@opt.x
def ba(q,a):return float(50*(a[q].mean()+(~a[~q]).mean()))
assert abs(ba(labels,frozen>0)-56.27386180149999)<1e-10
actual=online(labels,0); neg=online(labels,7)
j=370;mut=labels.copy();mut[j:]=~mut[j:]
ok=close-d<=close[j]
assert np.array_equal(online(mut,0)[ok],actual[ok])
pool={"TWIN":o,"frozen":frozen,"online":actual,"delay7":neg}
output={}
for k,m in {"all":np.ones(len(close),bool),"2020":close<date(2021),"2021":close>=date(2021)}.items():
 q=labels[m]; base=o[m]>0; dt=close[m];b=(dt-dt[0])//(7*d);n=int(b.max())+1
 sample=np.random.default_rng(20219).integers(0,n,(2000,n))
 def bound(a,r):
  delta=a.astype(int)-r.astype(int)
  cell=np.array([np.bincount(b,weights=w,minlength=n) for w in [q,~q,delta*q,-delta*~q]])
  up,dn,dp,dm=cell[:,sample].sum(2)
  assert (up>0).all() and (dn>0).all()
  return float(np.quantile(50*(dp/up+dm/dn),.05))
 results={}
 for name,v in pool.items():
  g=v[m];a=g>0
  results[name]={"ba":ba(q,a),"repairs":int(((a==q)&(base!=q)).sum()),"harms":int(((a!=q)&(base==q)).sum()),
   "brier_shifted":float(np.mean((expit(g)-q)**2)),"logloss_shifted":float(np.mean(np.logaddexp(0,g)-q*g)),
   "lower95_vs_TWIN_pp":bound(a,base)}
 output[k]={"n":int(m.sum()),"results":results,"online_lower_vs_controls_pp":{k:bound(actual[m]>0,v[m]>0) for k,v in pool.items() if k!="online"}}
print(json.dumps({"train":int(tr.sum()),"causal_prefix_verified":int(ok.sum()),"btc_hashes":hashes,"calendar_fixture_ltc_hashes":hashes_ltc,"bank_sha256":hh.hexdigest(),"rows":output},indent=2))
