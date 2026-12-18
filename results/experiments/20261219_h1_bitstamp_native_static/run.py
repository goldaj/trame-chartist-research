"""Native BTC hourly fixed static models, exact cutoff and stale comparison."""
from pathlib import Path
import numpy as np
from decimal import Decimal
import sys,json,hashlib
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler
def utc(d):return int(np.datetime64(d,"s").astype(int))
h=3600;B={}; hashes={};source={}
for a,b in (("2019-08","2019-09"),("2019-09","2019-10"),("2019-11","2019-12"),("2019-12","2020-01")):
 p=Path(sys.argv[1])/(a+".json");rb=p.read_bytes()
 hashes[a]=hashlib.sha256(rb).hexdigest(); x=json.loads(rb)["data"];assert x["pair"]=="BTC/USD"
 good=[]
 for row in x["ohlc"]:
  t=int(row["timestamp"]); assert t%h==0 and utc(a+"-01")<=t<utc(b+"-01") and t+h not in B
  o,hi,lo,c,v=[Decimal(row[k]) for k in ("open","high","low","close","volume")]
  assert all(q.is_finite() for q in (o,hi,lo,c,v)) and 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0
  B[t+h]=(o,hi,lo,c);good.append(t)
 source[a]={"rows":len(good),"missing":(utc(b+"-01")-utc(a+"-01"))//h-len(good)}
p=Path(sys.argv[2]); bh=hashlib.sha256(p.read_bytes()).hexdigest(); assert bh=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(p,allow_pickle=False) as z:
 t=z["t"];assert t.max()<utc("2022-01-01")
 present=[i for i,v in enumerate(t) if (utc("2019-08-01")<=v<utc("2019-10-01") or utc("2019-11-01")+h<=v<utc("2020-01-01")) and v in B and v-h in B and v-2*h in B]
 paired=np.array([i for i in present if t[i]-2*h-604800 in B])
 t=t[paired];y=z["y"][paired];cut=z["cut"][paired];prior=z["prior"][paired]
native=np.array([B[j][3]>B[j-h][3] for j in t])
bad=int((native!=y).sum())
if bad:
 print(json.dumps({"status":"label gate failed","paired":len(t),"mismatches":bad,"hashes":hashes,"bank_sha256":bh},indent=2))
 sys.exit(0)
assert len(t)>2400
o=t-h;tr=t<utc("2019-10-01");de=o>=utc("2019-11-01")
assert np.all(tr|de)
def features(close):
 o,hi,lo,c=map(float,B[close])
 return [np.log(c/o),np.log(hi/lo),(c-lo)/(hi-lo) if hi>lo else .5]
X=np.array([features(j-2*h) for j in t]); Z=np.array([features(j-2*h-604800) for j in t])
def logit(q):
 q=np.clip(q,1e-6,1-1e-6)
 return np.log(q/(1-q))
ref=cut>prior
off=logit(cut)-logit(prior)
def fit(X,offset):
 X=np.c_[np.ones(len(X)),StandardScaler().fit(X[tr]).transform(X)]
 u=X[tr];v=y[tr];a=offset[tr]
 def loss(w):
  l=a+u@w
  return (float(np.mean(np.logaddexp(0,l)-v*l)+.0015*(w[1:]@w[1:])),u.T@(expit(l)-v)/len(v)+.003*np.r_[0,w[1:]])
 op=minimize(loss,np.zeros(X.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12});assert op.success
 return (X@op.x+offset)>0
pred={"CUT":ref,"standalone":fit(X,np.zeros_like(off)),"offset":fit(X,off),"stale_offset":fit(Z,off)}
def score(bit):
 T=t[bit];yy=y[bit];b=ref[bit];nW=(T-T[0])//604800;w=int(nW.max())+1
 ix=np.random.default_rng(6993).integers(0,w,(2000,w))
 m={}
 for k,p in pred.items():
  p=p[bit];u=p.astype(int)-b.astype(int)
  cells=np.array([np.bincount(nW,weights=v,minlength=w) for v in [yy,~yy,u*yy,-u*~yy]])
  pos,neg,gp,gn=cells[:,ix].sum(2)
  assert (pos>0).all() and (neg>0).all()
  m[k]={"ba":50*(float(np.mean(p[yy]))+float(np.mean(~p[~yy]))),
   "repairs":int(((p==yy)&(b!=yy)).sum()),"harms":int(((p!=yy)&(b==yy)).sum()),
   "lower95_vs_CUT_pp":float(np.quantile(50*(gp/pos+gn/neg),.05))}
 return {"n":int(bit.sum()),"results":m}
print(json.dumps({"status":"exact labels verified","train":int(tr.sum()),"eligible_before_stale_join":len(present),"dropped_for_stale":len(present)-len(t),"source":source,"hashes":hashes,"bank_sha256":bh,
 "pooled":score(de),"Nov":score(de&(o<utc("2019-12-01"))),"Dec":score(de&(o>=utc("2019-12-01")))},indent=2))
