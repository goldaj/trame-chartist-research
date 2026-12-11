"""Fetch out-of-reserve Deribit DVOL samples; publish aggregate checks only."""
from datetime import datetime,timezone
from hashlib import sha256
from urllib.parse import urlencode
from urllib.request import urlopen
import json
DAY=86_400_000
BASE="https://www.deribit.com/api/v2/public/get_volatility_index_data"
WINDOWS=(("pre","2020-12-01","2021-01-01"),("post","2021-04-01","2022-01-01"))
def ts(d):
 return int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp()*1000)
def get(a,b):
 u=BASE+"?"+urlencode(dict(currency="BTC",start_timestamp=ts(a),end_timestamp=ts(b)-1,resolution="1D"))
 with urlopen(u,timeout=12) as res:
  assert res.geturl()==u
  data=res.read(900_001)
 assert len(data)<=900_000
 j=json.loads(data)
 if "error" in j:return {"rpc_code":j["error"]["code"]}
 x=j["result"]; rows=x["data"]
 assert all(len(q)==5 for q in rows)
 t=[q[0] for q in rows]
 assert t==sorted(set(t)) and all(ts(a)<=z<ts(b) for z in t)
 assert all(0<q[3]<=min(q[1],q[4])<=max(q[1],q[4])<=q[2] for q in rows)
 assert all(z%DAY==0 for z in t)
 return dict(n=len(t),min_timestamp=min(t,default=None),max_timestamp=max(t,default=None),
             grid_missing=(ts(b)-ts(a))//DAY-len(t),continuation=x.get("continuation") is not None,
             sha256=sha256(json.dumps(rows,separators=(",",":")).encode()).hexdigest())
if __name__=="__main__":
 print(json.dumps({tag:get(a,b) for tag,a,b in WINDOWS},indent=2,sort_keys=True))
