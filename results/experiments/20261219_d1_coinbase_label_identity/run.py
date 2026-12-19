from decimal import Decimal
import sys,json,hashlib
from pathlib import Path
import numpy as np
d=86400
def utc(s):return int(np.datetime64(s,"s").astype(int))
p=Path(sys.argv[3])
with np.load(p,allow_pickle=False) as z:
 hh=hashlib.sha256()
 for k in z.files:hh.update(k.encode());hh.update(z[k].tobytes())
 assert hh.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 ticks=z["t"]; assert ticks.max()<utc("2022-01-01")
 f={int(k):bool(y) for k,y in zip(ticks,z["y"])}
out={}
for yr in (2018,2019,2020,2021):
 start=utc(f"{yr}-07-01");stop=utc(f"{yr}-10-01")
 base=(Path(sys.argv[1] if yr<2020 else sys.argv[2])/f"{yr}.json").read_bytes()
 peer=(Path(sys.argv[4])/f"{yr}.json").read_bytes()
 x=json.loads(base)["data"];assert x["pair"]=="BTC/USD"
 B={};A={}
 for row in x["ohlc"]:
  t=int(row["timestamp"])
  if not start<=t<stop:continue
  assert t%d==0 and t not in B
  B[t]=Decimal(row["close"])
  assert B[t].is_finite() and B[t]>0
 dropped=0
 for row in json.loads(peer,parse_float=Decimal):
  assert len(row)==6
  t=int(row[0])
  if not start<=t<stop:dropped+=1;continue
  assert t%d==0 and t not in A
  lo,hi,o,c,v=map(Decimal,row[1:]);assert all(x.is_finite() for x in (lo,hi,o,c,v)) and 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0
  A[t]=c
 paired=bad=near=far=near_mismatch=far_mismatch=0
 for t in sorted(A):
  if t not in B or t-d not in B or t-d not in A or t+d not in f:continue
  paired+=1; b=B[t]>B[t-d]; a=A[t]>A[t-d]
  bad+=int(b!=f[t+d])
  if abs(B[t]/B[t-d]-1)<=Decimal(".001"):
   near+=1;near_mismatch+=int(a!=b)
  else:
   far+=1;far_mismatch+=int(a!=b)
 out[str(yr)]={"bitstamp_rows":len(B),"coinbase_rows":len(A),"dropped_out_of_range_before_values":dropped,"paired":paired,"bad_vs_bank":bad,
   "small_labels":near,"small_venue_differences":near_mismatch,"larger_labels":far,"larger_venue_differences":far_mismatch,
   "bitstamp_sha256":hashlib.sha256(base).hexdigest(),"coinbase_sha256":hashlib.sha256(peer).hexdigest()}
print(json.dumps({"bank_sha256":hh.hexdigest(),"rows":out},indent=2))
