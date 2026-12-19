import hashlib, json, sys
from itertools import product
from pathlib import Path
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
D=86400
def start(y):return int(np.datetime64(f"{y}-01-01","s").astype(int))
def perm(x):return np.r_[x[:-3][::-1],x[-3:]]
def rec(x):
 return [next((d for d in range(1,len(x)-j+1) if np.array_equal(x[-j-d:len(x)-d],x[-j:])),15) for j in (2,3)]
changed=0
for w in product((-1,0,1),repeat=6):
 x=np.array(w);p=perm(x)
 assert np.array_equal(x[-3:],p[-3:]) and np.array_equal(np.sort(x),np.sort(p))
 changed+=rec(x)!=rec(p)
assert changed>0
shape={};close={};hashes={}
for yr in (2018,2019,2020,2021):
 data=(Path(sys.argv[1] if yr<2020 else sys.argv[2])/f"{yr}.json").read_bytes()
 hashes[str(yr)]=hashlib.sha256(data).hexdigest()
 x=json.loads(data)["data"];assert x["pair"]=="ETH/USD"
 last=-1
 for row in x["ohlc"]:
  t=int(row["timestamp"]); assert t>D and t%D==0 and start(yr)-D<=t<start(yr+1) and t>last;last=t
  if t<start(yr):continue
  o,h,l,c=[float(row[k]) for k in ("open","high","low","close")]
  assert np.isfinite([o,h,l,c]).all() and 0<l<=min(o,c)<=max(o,c)<=h and t not in close
  close[t]=c;shape[t]=(c-o)/(h-l) if h>l else 0
t=np.array([v+D for v in sorted(close) if all(v+D-j*D in close for j in range(1,17))]);assert t.max()<=start(2022)
X=[];Z=[];P=[];Y=[];R=[]
for a in t:
 b=np.array([shape[a-j*D] for j in range(16,2,-1)])
 w=(b>1/3).astype(int)-(b< -1/3).astype(int)
 X.append(np.r_[[(w==i).mean() for i in (-1,0,1)],w[-1],b[-1]])
 Z.append(rec(w));P.append(rec(perm(w)))
 Y.append(close[a-D]>close[a-2*D]);R.append(close[a-3*D]>close[a-4*D])
tr=t<=start(2020);dv=~tr;y=np.array(Y); q=y[dv]
assert int(dv.sum())==731
def fit(A):
 s=StandardScaler().fit(A[tr])
 f=LogisticRegression(C=1.,max_iter=1000,class_weight="balanced",random_state=20219).fit(s.transform(A[tr]),y[tr])
 return f.predict_proba(s.transform(A[dv]))[:,1]>.5
b=fit(np.array(X));r=fit(np.c_[X,Z]);p=fit(np.c_[X,P])
week=(t[dv]-t[dv][0])//(7*D);n=int(week.max())+1
ix=np.random.default_rng(20219).integers(0,n,(2000,n))
def score(a,base):
 d=a.astype(int)-base.astype(int)
 stats=np.array([np.bincount(week,weights=w,minlength=n) for w in [q,~q,d*q,-d*~q]])
 up,down,rup,rdown=stats[:,ix].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return {"BA":float(50*(a[q].mean()+(~a[~q]).mean())),
 "lower95_vs_content_pp":float(np.quantile(50*(rup/up+rdown/down),.05))}
print(json.dumps({"train":int(tr.sum()),"dev":int(dv.sum()),"fixture_words":729,"fixture_diff":changed,
 "rows":{k:score(a,b) for k,a in {"content":b,"distances":r,"permuted":p,"persistence":np.array(R)[dv]}.items()},
 "lower95_real_vs_permuted":score(r,p)["lower95_vs_content_pp"],"archive_sha256":hashes},indent=2))
