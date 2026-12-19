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
 ticks=z["t"]; assert ticks.max()<start(2022)
 i=np.array([i for i,t in enumerate(ticks) if start(2018)<=t and all(t-j*D in X for X in (B,L) for j in (1,2,3,4,6))])
 t=ticks[i]; labels=z["y"][i]; twin=z["additive"][i]>z["prior"][i]
def make(X):
 y=[];a=[]
 for l in t:
  y.append(X[l-D][2]>X[l-2*D][2])
  h,lo,c=X[l-3*D]
  a.append([np.log(c/X[l-4*D][2]),np.log(c/X[l-6*D][2]),np.log(h/lo)])
 return np.array(a),np.array(y)
xb,yb=make(B); xl,yl=make(L);assert np.array_equal(yb,labels)
tr=t<start(2020); de=~tr
assert tr.sum()>700 and de.sum()==731
def pred(a,y,b):
 s=StandardScaler().fit(a[tr]); x=s.transform(a[tr]); z=s.transform(b[de])
 f=LogisticRegression(C=1.,max_iter=1000,class_weight="balanced",random_state=20219).fit(x,y[tr])
 return f.predict_proba(z)[:,1]>.5
week=(t[de]-t[de][0])//(7*D); n=int(week.max())+1
ix=np.random.default_rng(20219).integers(0,n,(2000,n))
def res(a,b,y):
 delta=a.astype(int)-b.astype(int)
 stats=np.array([np.bincount(week,weights=w,minlength=n) for w in [y,~y,delta*y,-delta*~y]])
 up,down,rup,rdown=stats[:,ix].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return {"BA":float(50*(a[y].mean()+(~a[~y]).mean())),
 "lower95_vs_native_pp":float(np.quantile(50*(rup/up+rdown/down),.05)),
 "repairs":int(((a==y)&(b!=y)).sum()),"harms":int(((a!=y)&(b==y)).sum())}
def group(x,y,other,yo,xf):
 nat=pred(x,y,x); tf=pred(other,yo,x); pers=x[de,0]>0
 return {k:res(v,nat,y[de]) for k,v in {"native":nat,"transfer":tf,"pers":pers,**xf}.items()}
print(json.dumps({"train":int(tr.sum()),"dev":int(de.sum()),"BTC":group(xb,yb,xl,yl,{"TWIN":twin[de]}),
 "LTC":group(xl,yl,xb,yb,{}),"btc_hashes":bhash,"ltc_hashes":lhash,"bank_sha256":hh.hexdigest()},indent=2))
