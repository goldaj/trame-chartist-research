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
def count(m):
 n=int(m.sum())
 return {"n":n,"different_binary":int(((u>0)!=(e>0))[m].sum()),
 "strict_opposites":int((u[m]*e[m]==-1).sum()),
 "with_one_tie_binary_difference":int(((((u>0)!=(e>0))&((u==0)|(e==0)))[m]).sum())}
out={"USD_hours":len(U),"EUR_hours":len(E),"same_closure":len(both),"total":count(np.ones(len(t),bool)),
 "usd_size_quartiles":{str(k+1):count(b==k) for k in range(4)},"usd_sha256":H1,"eur_sha256":H2}
assert out["total"]["different_binary"]==out["total"]["strict_opposites"]+out["total"]["with_one_tie_binary_difference"]
print(json.dumps(out,indent=2))
