from csv import DictReader
from collections import Counter
from datetime import date
from hashlib import sha256
from pathlib import Path
import json
raw=Path("world_cfe_vx_volume/cfe_cross_2017_2021.csv").read_bytes()
assert sha256(raw).hexdigest()=="b6fef2f6bd8a2bf31b311b8bb1dffadb69d62dff0568b203992ed704c7dacb35"
rows=list(DictReader(raw.decode().splitlines()))
def flags(k,row):
 a,b=(row[k+"_"+z] for z in ("volume","oi"))
 if not a or not b:return "missing"
 v,o=int(a),int(b)
 return "both_positive" if v>0 and o>0 else "volume_zero_oi_positive" if v==0 and o>0 else "oi_zero_volume_positive" if o==0 and v>0 else "both_zero"
out={}
for k,start in (("credit_HY","2018-09-10"),("credit_IG","2018-10-08")):
 zs=[(r["date"],flags(k,r)) for r in rows]
 assert all(a<b for (a,_),(b,_) in zip(zs,zs[1:]))
 first=min(d for d,q in zs if q=="both_positive")
 z={d:flag for d,flag in zs}
 out[k]=dict(launch=start,first_both_positive=first,
   before=Counter(q for d,q in zs if d<start),
   launch_to_first=Counter(q for d,q in zs if start<=d<first),
   calendar_delay=(date.fromisoformat(first)-date.fromisoformat(start)).days,
   launch_row=z.get(start),by_year={yr:Counter(q for d,q in zs if d.startswith(yr)) for yr in ("2020","2021")})
allow=lambda r, k:flags(k,r) in ("both_positive","volume_zero_oi_positive")
def common(r):return allow(r,"credit_HY") and allow(r,"credit_IG")
out["common"]={}
for yr in ("2020","2021"):
 a=[(i,r) for i,r in enumerate(rows) if r["date"].startswith(yr)]
 out["common"][yr]=dict(rows=len(a),can_use_current=sum(common(r) for i,r in a),
  can_use_three=sum(all(common(rr) for rr in rows[i-2:i+1]) for i,r in a),
  strict_all_volumes_positive=sum(all(flags(k,rr)=="both_positive" for k in ("credit_HY","credit_IG") for rr in rows[i-2:i+1]) for i,r in a))
print(json.dumps(out,indent=2))
