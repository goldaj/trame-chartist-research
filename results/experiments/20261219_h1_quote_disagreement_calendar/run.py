from decimal import Decimal as F
from pathlib import Path
import hashlib,json,sys
import numpy as np
H=3600
def dt(s):return int(np.datetime64(s,"s").astype(int))
def sign(a,b):return int(a>b)-int(a<b)
assert sign(F(12),F(10))==sign(F(36),F(30))
assert sign(F(12),F(10))!=sign(F(12)*F(2),F(10)*F(3))
def load(folder,pair):
 C={}; hash={}
 for m in range(1,7):
  month=f"2018-{m:02}"
  b=(Path(folder)/(month+".json")).read_bytes();hash[month]=hashlib.sha256(b).hexdigest()
  a=json.loads(b)["data"];assert a["pair"]==pair
  begin=dt(month);end=int((np.datetime64(month,"M")+1).astype("datetime64[s]").astype(int))
  last=-1
  for x in a["ohlc"]:
   t=int(x["timestamp"]);assert begin<=t<end and t%H==0 and last<t and t+H not in C;last=t
   v=F(x["close"]);assert v.is_finite() and v>0
   C[t+H]=v
 return C,hash
U,H1=load(sys.argv[1],"BTC/USD");E,H2=load(sys.argv[2],"BTC/EUR")
both=sorted(set(U)&set(E)); t=[i for i in both if i-H in U and i-H in E]
u=np.array([sign(U[i],U[i-H]) for i in t]);e=np.array([sign(E[i],E[i-H]) for i in t])
x=np.array([float(abs(U[i]/U[i-H]-1)) for i in t]);cuts=np.quantile(x,[.25,.5,.75])
b=np.searchsorted(cuts,x,side="right")

t=np.array(t);w=((t-H)//86400+3)%7>=5
assert ((dt("2018-01-06")//86400+3)%7)==5
diff=(u>0)!=(e>0)
assert len(t)==4343 and diff.sum()==510
g=(t-H-dt("2018-01-01"))//604800;n=int(g.max())+1
masks=[(b==i)&(w==z) for i in range(4) for z in (False,True)]
counts=np.array([np.bincount(g,weights=m,minlength=n) for m in masks])
errs=np.array([np.bincount(g,weights=m&diff,minlength=n) for m in masks])
res=[]
for j in range(4):
 vals=[(int(counts[k].sum()),int(errs[k].sum())) for k in (2*j,2*j+1)]
 res.append({"quartile":j+1,"weekday":vals[0],"weekend":vals[1]})
def effect(M,E):
 assert np.all(M>0)
 return 100*((E[1::2]/M[1::2])-(E[::2]/M[::2])).mean(axis=0)
s=np.random.default_rng(7611).integers(0,n,(2000,n))
ci=np.quantile(effect(counts[:,s].sum(axis=2),errs[:,s].sum(axis=2)),[.05,.95]).tolist()
print(json.dumps({"weekend":[int(w.sum()),int((diff&w).sum())],"weekday":[int((~w).sum()),int((diff&~w).sum())],
 "quartiles":res,"std_weekend_minus_weekday_pp":float(effect(counts.sum(axis=1),errs.sum(axis=1))),"percentiles_05_95_pp":ci,
 "USD_sha256":H1,"EUR_sha256":H2},indent=2))
