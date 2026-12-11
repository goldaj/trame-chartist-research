import json
from datetime import datetime,timezone
from hashlib import sha256
from urllib.parse import urlencode
from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor
DAY=86400000;H=3600000
BASE="https://www.deribit.com/api/v2/public/get_volatility_index_data"
DATES=("2021-04-15","2021-10-15")
def ts(d):
 return int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp()*1000)
def get(d,resolution):
 t=ts(d)
 u=BASE+"?"+urlencode(dict(currency="BTC",start_timestamp=t-DAY,end_timestamp=t+DAY-1,resolution=resolution))
 with urlopen(u,timeout=12) as res:
  assert res.geturl()==u
  data=res.read(900001)
 assert len(data)<=900000
 j=json.loads(data)["result"]
 x=j["data"]
 assert all(len(q)==5 for q in x)
 tt=[q[0] for q in x]
 assert tt==sorted(set(tt)) and all(t-DAY<=z<t+DAY for z in tt)
 return x,j.get("continuation")
def agg(rows):
 return rows[0][1],max(r[2] for r in rows),min(r[3] for r in rows),rows[-1][4]
def compare(t,d,h):
 x=[r[1:] for r in d if r[0]==t]
 out={}
 for name,b in (("labeled_as_open",t),("labeled_as_close",t-DAY)):
  v=[r for r in h if b<=r[0]<b+DAY]
  out[name]={"n":len(v)}
  if len(x)==1 and [r[0] for r in v]==list(range(b,b+DAY,H)):
   delta=[round(abs(a-b),10) for a,b in zip(x[0],agg(v))]
   out[name].update(max_error=max(delta),fields_within_0_001=sum(z<=.001 for z in delta))
 return out
def main():
 plan=[(d,r) for d in DATES for r in ("1D","3600")]
 with ThreadPoolExecutor(max_workers=2) as ex: raw=list(ex.map(lambda p:get(*p),plan))
 out={}
 for i,d in enumerate(DATES):
  (day,c),(hour,c2)=raw[2*i:2*i+2]
  out[d]={**compare(ts(d),day,hour),"pins":[sha256(json.dumps(z,separators=(",",":")).encode()).hexdigest() for z in (day,hour)],
          "continuation":[c is not None,c2 is not None]}
 return out
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))
