from decimal import Decimal as F
import hashlib,json,sys
from pathlib import Path
import numpy as np
H=3600
def dt(s):return int(np.datetime64(s,"s").astype(int))
p=Path(sys.argv[3]);digest=hashlib.sha256(p.read_bytes()).hexdigest()
assert digest=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(p,allow_pickle=False) as z:
 t=z["t"];assert t.max()<dt("2022-01-01")
 bank=dict(zip(t,z["y"]))
def sign(a,b):return int(a>b)-int(a<b)
res={}
for yr,root,months in ((2018,sys.argv[1],range(1,7)),(2019,sys.argv[2],(8,9,11,12))):
 O={};C={};f={}
 for m in months:
  name=f"{yr}-{m:02}"
  a=(Path(root)/(name+".json")).read_bytes();f[name]=hashlib.sha256(a).hexdigest()
  obj=json.loads(a)["data"];assert obj["pair"]=="BTC/USD"
  lo,hi=dt(name),int((np.datetime64(name,"M")+1).astype("datetime64[s]").astype(int))
  last=-1
  for x in obj["ohlc"]:
   t=int(x["timestamp"]);assert lo-H<=t<hi and t%H==0 and last<t;last=t
   if t<lo:continue
   o,c=F(x["open"]),F(x["close"]);assert min(o,c)>0 and t+H not in C
   C[t+H]=c; O[t+H]=o
 t=[i for i in sorted(C) if i-H in C]
 y=np.array([sign(C[i],C[i-H]) for i in t]);z=np.array([sign(C[i],O[i]) for i in t])
 eligible=[j for j,h in enumerate(t) if h in bank];assert all((y[j]>0)==bank[t[j]] for j in eligible)
 v=np.array([float(abs(C[i]/C[i-H]-1)) for i in t]); tiny=v<np.quantile(v,.25)
 diff=(y>0)!=(z>0);opp=(y*z==-1)
 res[str(yr)]={"pairs":len(t),"labels_checked":len(eligible),"opening_jumps":sum(O[i]!=C[i-H] for i in t),
  "binary_disagreements":int(diff.sum()),"strict_opposites":int(opp.sum()),
  "disagreements_including_tie":int((diff&~opp).sum()),"small_quartile_n":int(tiny.sum()),
  "small_quartile_disagreements":int((tiny&diff).sum()),"sources":f}
print(json.dumps({"rows":res,"bank":digest},indent=2))
