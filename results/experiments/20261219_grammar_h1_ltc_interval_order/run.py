"""Predict LTC/USD hourly labels using interval relations on closed bars."""
from pathlib import Path
from itertools import combinations,product
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler
import hashlib,sys,json
def date(d): return int(np.datetime64(d,"s").astype(int))
h=3600;C={};hashes={}
for month,following in (("2019-08","2019-09"),("2019-09","2019-10"),("2019-11","2019-12"),("2019-12","2020-01")):
 raw=(Path(sys.argv[1])/(month+".json")).read_bytes(); hashes[month]=hashlib.sha256(raw).hexdigest()
 x=json.loads(raw)["data"];assert x["pair"]=="LTC/USD";seen=-1
 for z in x["ohlc"]:
  t=int(z["timestamp"]); assert t>seen and t%h==0 and date(month)<=t<date(following);seen=t
  o,hi,lo,c,v=[float(z[k]) for k in ("open","high","low","close","volume")]
  assert np.isfinite([o,hi,lo,c,v]).all() and 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0 and t+h not in C
  C[t+h]=(o,hi,lo,c,v)
def pair(a,b):
 l,u=a;v,w=b
 dis=int(v>u)-int(w<l)
 inside=int(v<=l and u<=w and a!=b)-int(l<=v and w<=u and a!=b)
 ratio=max(0,min(u,w)-max(l,v))/(max(u,w)-min(l,v)) if max(u,w)>min(l,v) else 1.
 centre=int(v+w>l+u)-int(v+w<l+u)
 return np.array([dis,inside,ratio,centre])
I=list(combinations(range(1,6),2))
for a,b in product(I,repeat=2):
 n=pair(a,b);m=pair((-a[1],-a[0]),(-b[1],-b[0]))
 assert np.allclose(m,n*np.array([-1,1,1,-1]))
 assert np.allclose(pair(b,a),n*np.array([-1,-1,1,-1]))
 assert np.allclose(pair(tuple(3*v for v in a),tuple(3*v for v in b)),n)
t=np.array([v for v in sorted(C) if ((date("2019-08-01")<=v<date("2019-10-01")) or (date("2019-11-01")<=v<date("2020-01-01"))) and all(v-k*h in C for k in range(5))])
train=t<date("2019-10-01");test=~train
y=np.array([C[v][3]>C[v-h][3] for v in t]);refall=np.array([C[v-2*h][3]>C[v-3*h][3] for v in t])
def chart(t):
 a=[C[t-n*h] for n in (4,3,2)]
 r=np.array([np.log(c/o) for o,hi,lo,c,v in a])
 W=np.r_[r[-1],[np.log(hi/lo) for o,hi,lo,c,v in a],r.sum(),np.log1p(a[-1][4])]
 a,b,c=[(lo,hi) for o,hi,lo,c,v in a]
 return W,np.r_[pair(a,b),pair(b,c)],np.r_[pair(b,a),pair(a,c)]
W,E,P=(np.stack(v) for v in zip(*(chart(v) for v in t)))
offset=np.zeros(len(y));o=t-h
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
q=y[test]; ref=refall[test]; utc_days=o[test]//86400; day=(utc_days-utc_days[0])//7; n=int(day.max())+1
sample=np.random.default_rng(7611).integers(0,n,(2000,n))
def ba(a): return 50*(np.mean(a[q])+np.mean(~a[~q]))
def bound(a,b):
 d=a.astype(int)-b.astype(int)
 stats=np.array([np.bincount(day,weights=w,minlength=n) for w in [q,~q,d*q,-d*~q]])
 up,down,rup,rdown=stats[:,sample].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return float(np.quantile(50*(rup/up+rdown/down),.05))
pred={"persist":ref,"content":fit(W),"interval":fit(np.c_[W,E]),"permuted":fit(np.c_[W,P])}
results={k:{"ba":ba(a),"repairs":int(((a==q)&(ref!=q)).sum()),"harms":int(((a!=q)&(ref==q)).sum()),"lower95_vs_persist_pp":bound(a,ref)} for k,a in pred.items()}
print(json.dumps({"train":int(train.sum()),"test":int(test.sum()),"synthetic_pairs":len(I)**2,"results":results,"pair_lower_interval_pp":{k:bound(pred["interval"],pred[k]) for k in ("persist","content","permuted")},"hashes":hashes},indent=2))
