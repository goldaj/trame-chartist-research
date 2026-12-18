"""Native hourly label identity; shifted comparisons are never predictors."""
from pathlib import Path
import numpy as np
from decimal import Decimal
import sys,json,hashlib
def utc(d):return int(np.datetime64(d,"s").astype(int))
h=3600; B={}; counts={}; hashes={}
for tag,a,b in (("Nov","2019-11-11","2019-11-18"),("Dec","2019-12-09","2019-12-16")):
 p=Path(sys.argv[1])/(tag+".json");rb=p.read_bytes();x=json.loads(rb)["data"];assert x["pair"]=="BTC/USD"
 hashes[tag]=hashlib.sha256(rb).hexdigest(); good=[]
 for row in x["ohlc"]:
  t=int(row["timestamp"]); assert t%h==0 and utc(a)<=t<utc(b) and t+h not in B
  o,hi,lo,c,v=[Decimal(row[k]) for k in ("open","high","low","close","volume")]
  assert all(q.is_finite() for q in (o,hi,lo,c,v)) and 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0
  B[t+h]=c;good.append(t)
 counts[tag]={"returned":len(good),"missing":168-len(good),"exact_ordered_grid":good==list(range(utc(a),utc(b),h))}
p=Path(sys.argv[2]); bh=hashlib.sha256(p.read_bytes()).hexdigest(); assert bh=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(p,allow_pickle=False) as z:
 t=z["t"];assert t.max()<utc("2022-01-01")
 main=[i for i,v in enumerate(t) if v in B and v-h in B]
 paired=[i for i in main if t[i]-2*h in B and t[i]+h in B]
 labels=z["y"]
 def score(index,shift):
  alt=np.array([B[t[i]+shift*h]>B[t[i]+(shift-1)*h] for i in index])
  truth=labels[index]
  return {"n":len(index),"wrong":int((alt!=truth).sum()),"agreement":float(np.mean(alt==truth))}
 out={"input":counts,"main":score(main,0),"same_panel":{str(k):score(paired,k) for k in (-1,0,1)},
  "source_sha256":hashes,"bank_sha256":bh}
print(json.dumps(out,indent=2))
