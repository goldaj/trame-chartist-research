"""LTC signed-stack token, native daily bars, fail closed on frozen-label disagreement."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler

def date(y): return int(np.datetime64(f"{y}-01-01","s").astype(int))
d=86400
LTC={}; hashes_ltc={}; counts_ltc={}
for yr in (2018,2019,2020,2021):
 p=Path(sys.argv[1])/f"{yr}.json"; b=p.read_bytes()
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
from itertools import product
def advance(stack,removed,value):
 if value:
  while stack and stack[-1]*value<0 and abs(stack[-1])<abs(value):
   removed=1 if stack.pop()>0 else -1
  stack.append(value)
 return removed
def getstate(word):
 stack=[];removed=0
 for value in word: removed=advance(stack,removed,value)
 return stack,removed
def token(word):
 stack,d=getstate(word); total=sum(map(abs,word))
 return np.array([len(stack)/len(word),d,sum(stack)/total if total else 0.])
for seq in product((-1,0,1),repeat=7):
 x=token(seq)
 assert np.array_equal(token(tuple(-v for v in seq)),x*np.array([1,-1,-1]))
 assert np.array_equal(token(tuple(3*v for v in seq)),x)
 stack=[];flag=0
 for i in range(len(seq)):
  flag=advance(stack,flag,seq[i])
  assert (stack,flag)==getstate(seq[:i+1])
t=np.array([k+d for k in sorted(LTC) if k+d<date(2022) and all(k-j*d in LTC for j in range(1,9))],dtype=int)
tr=t<date(2020);dv=~tr
y=np.array([LTC[k-d]>LTC[k-2*d] for k in t]);twin=np.array([LTC[k-2*d]>LTC[k-3*d] for k in t]);prior=np.full(len(t),.5)
def chart(origin):
 c=np.log([LTC[origin-i*d] for i in range(8,0,-1)])
 r=np.diff(c)
 return [r.sum(),r[-1],abs(r).sum(),(r>0).sum()], token(r), token(r[[0,3,1,4,2,5,6]])
S,F,D=(np.stack(a) for a in zip(*(chart(i-d) for i in t)))
off=np.zeros(len(t))
def fit(X):
 x=StandardScaler().fit(X[tr]).transform(X)
 x=np.c_[np.ones(len(x)),x]; X=x[tr];Y=y[tr];o=off[tr]
 def score(w):
  l=o+X@w
  return (np.mean(np.logaddexp(0,l)-Y*l)+.0015*(w[1:]@w[1:]),
     X.T@(expit(l)-Y)/len(Y)+.003*np.r_[0,w[1:]])
 opt=minimize(score,np.zeros(x.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12})
 assert opt.success; return off[dv]+x[dv]@opt.x>0
q=y[dv];base=twin[dv];days=(t[dv]-t[dv][0])//(7*d);n=int(days.max())+1
sample=np.random.default_rng(20219).integers(0,n,(2000,n))
def score(p,base=base):
 def ba(a):return 50*(np.mean(a[q])+np.mean(~a[~q]))
 change=p.astype(int)-base.astype(int)
 stats=np.array([np.bincount(days,weights=w,minlength=n) for w in [q,~q,change*q,-change*~q]])
 up,down,rup,rdown=stats[:,sample].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return {"ba":ba(p),"repairs":int(((p==q)&(base!=q)).sum()),"harms":int(((p!=q)&(base==q)).sum()),"lower95_vs_persist_pp":float(np.quantile(50*(rup/up+rdown/down),.05))}
pred={"persist":base,"static":fit(S),"stack":fit(np.c_[S,F]),"permuted":fit(np.c_[S,D])}
res={k:score(a) for k,a in pred.items()}
pair={k:score(pred["stack"],pred[k])["lower95_vs_persist_pp"] for k in ("static","permuted")}
print(json.dumps({"status":"scored on native LTC labels","synthetic_words":2187,"train":int(tr.sum()),"dev":int(dv.sum()),"pair_lower_stack_pp":pair,"ltc_hashes":hashes_ltc,"ltc_rows":counts_ltc,"rows":res},indent=2))
