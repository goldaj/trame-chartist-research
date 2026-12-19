"""LTC/USD H+1 extrema timing; not a prospective or trading test."""
from pathlib import Path
import csv, io, json, zipfile, hashlib, sys, collections
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler

def date(d): return int(np.datetime64(d,"s").astype(int))
def load(folder,pair):
 A={}; hashes={}; counts={}
 for month,following in (("2019-08","2019-09"),("2019-09","2019-10"),("2019-11","2019-12"),("2019-12","2020-01")):
  p=Path(folder)/(month+".json")
  data=p.read_bytes()
  hashes[month]=hashlib.sha256(data).hexdigest()
  x=json.loads(data)["data"]; assert x["pair"]==pair
  count=0; last=-1
  for row in x["ohlc"]:
   k=int(row["timestamp"]); assert k%3600==0 and k>last; last=k
   assert date(month)-3600<=k<date(following)
   if k<date(month): continue
   assert k not in A
   o,h,l,c,v=[float(row[f]) for f in ("open","high","low","close","volume")]
   assert np.isfinite([o,h,l,c,v]).all() and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
   A[k]=(np.log(c/o),np.log(h/l),np.log1p(v),c);count+=1
  counts[month]=count
 return A,hashes,counts

from itertools import product
H=3600
def token(w):
 c=np.r_[0,np.cumsum(w)]
 return np.array([c[-1],c.max(),c.min(),c.argmax()/len(w),c.argmin()/len(w)])
def perm(w): return np.r_[w[-2::-1],w[-1]]
for w in product((-1,0,1),repeat=6):
 r=np.array(w);v=perm(r)
 assert v[-1]==r[-1] and np.array_equal(np.sort(r),np.sort(v))
 z=token(r);a=token(-r)
 assert np.allclose(a,[-z[0],-z[2],-z[1],z[4],z[3]])
A,hashes,counts=load(sys.argv[1],"LTC/USD")
C={k+H:x[3] for k,x in A.items()}
t=np.array([v for v in sorted(C) if all(v-j*H in C for j in range(15))])
y=np.array([C[v]>C[v-H] for v in t]); train=t<=date("2019-10-01");dev=t>=date("2019-11-01")
assert np.all(train|dev) and t.max()<date("2020-01-02")
W=[];L=[];P=[]
for v in t:
 w=np.diff(np.log([C[v-j*H] for j in range(14,1,-1)]))
 assert len(w)==12
 W.append(np.r_[np.quantile(w,[0,.25,.5,.75,1]),w[-1],w@w])
 L.append(token(w));P.append(token(perm(w))[3:])
L=np.array(L)
def fit(A):
 A=StandardScaler().fit(A[train]).transform(A)
 X=np.c_[np.ones(len(A)),A];Z=X[train];Y=y[train]
 def fn(w):
  l=Z@w
  return (np.mean(np.logaddexp(0,l)-Y*l)+.0015*(w[1:]@w[1:]),Z.T@(expit(l)-Y)/len(Y)+.003*np.r_[0,w[1:]])
 opt=minimize(fn,np.zeros(X.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12});assert opt.success
 return X[dev]@opt.x>0
q=y[dev];day=(t[dev]-t[dev][0])//604800;n=int(day.max())+1
ix=np.random.default_rng(7611).integers(0,n,(2000,n))
def ba(a):return float(50*(a[q].mean()+(~a[~q]).mean()))
def bound(a,b):
 d=a.astype(int)-b.astype(int)
 stats=np.array([np.bincount(day,weights=w,minlength=n) for w in [q,~q,d*q,-d*~q]])
 up,down,rup,rdown=stats[:,ix].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return float(np.quantile(50*(rup/up+rdown/down),.05))
a={"quantiles":fit(np.array(W)),"content":fit(np.c_[W,L[:,:3]]),"extrema_times":fit(np.c_[W,L]),"permuted_times":fit(np.c_[W,L[:,:3],P])};b=a["content"]
print(json.dumps({"train":int(train.sum()),"dev":int(dev.sum()),"synthetic_words":729,"source_hashes":hashes,"source_rows":counts,
 "rows":{k:{"BA":ba(v),"lower95_vs_content_pp":bound(v,b)} for k,v in a.items()},
 "time_vs_permuted_lower_pp":bound(a["extrema_times"],a["permuted_times"]),
 "changed_vs_content":int((a["extrema_times"]!=b).sum())},indent=2))
