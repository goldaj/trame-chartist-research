from decimal import Decimal
from pathlib import Path
import numpy as np
import sys,json,hashlib
h=3600
B={}; rows={}
folder=Path(sys.argv[1])
for m in (4,5,6,10,11,12):
 month=f"2020-{m:02}"
 start=int(np.datetime64(month,"s").astype(int))
 stop=int((np.datetime64(month,"M")+1).astype("datetime64[s]").astype(int))
 raw=(folder/(month+".json")).read_bytes(); x=json.loads(raw)["data"]; assert x["pair"]=="BTC/USD"
 times=[int(z["timestamp"]) for z in x["ohlc"]]
 assert times==sorted(set(times)) and all(start<=z<stop and z%h==0 for z in times)
 for z in x["ohlc"]:
  t=int(z["timestamp"]); assert t+h not in B
  o,hi,lo,c,v=[Decimal(z[k]) for k in ("open","high","low","close","volume")]
  assert all(q.is_finite() for q in (o,hi,lo,c,v)) and 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0
  B[t+h]=c
 rows[month]={"expected":(stop-start)//h,"observed":len(times),"sha256":hashlib.sha256(raw).hexdigest(),"paired":0,"missing_bank":0,"disagreements":0}
p=Path(sys.argv[2]); bh=hashlib.sha256(p.read_bytes()).hexdigest()
assert bh=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(p,allow_pickle=False) as z:
 t=z["t"]; assert t.max()<int(np.datetime64("2022-01-01","s").astype(int))
 actual={int(q):bool(y) for q,y in zip(t,z["y"]) if int(q) in B and int(q)-h in B}
for t in B:
 if t-h not in B:continue
 m=str(np.datetime64(t-h,"s"))[:7]
 if t not in actual:
  rows[m]["missing_bank"]+=1
 else:
  rows[m]["paired"]+=1
  rows[m]["disagreements"]+=int((B[t]>B[t-h])!=actual[t])
missing=[str(np.datetime64(t,"s")) for t in sorted(B) if t-h in B and t not in actual]
bad=sum(r["disagreements"] for r in rows.values())
print(json.dumps({"paired":len(actual),"bad":bad,"missing_bank_labels":missing,"native_hours":len(B),"sufficient":all(r["observed"]/r["expected"]>=.99 for r in rows.values()) and bad==0 and len(actual)>0,"bank_sha256":bh,"months":rows},indent=2))
