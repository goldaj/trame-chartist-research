"""Technical qualification only, no target or fills inferred from quotes."""
import csv,gzip,io,json
from bisect import bisect_left
from collections import Counter
from datetime import datetime,timezone
from hashlib import sha256
from urllib.parse import urlparse
from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor
S=1_000_000; CAP=8*1024*1024
DATES=("2021-05-01","2021-09-01")
def one(day):
 tail="/bybit/liquidations/"+day.replace("-","/")+"/PERPETUALS.csv.gz"
 url="https://datasets.tardis.dev/v1"+tail
 with urlopen(url,timeout=10) as r:
  f=urlparse(r.geturl())
  assert r.status==200 and f.scheme=="https" and (r.geturl()==url or (f.hostname=="s3.us-east-1.wasabisys.com" and f.path.endswith(tail)))
  b=r.read(CAP+1)
 assert len(b)<=CAP
 start=int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp())*S
 counts=Counter();t=[];sides=[];ids=set();lat=[];symbols=Counter();prev=0;expanded=0
 with gzip.open(io.BytesIO(b),"rt") as f:
  def lines():
   nonlocal expanded
   for z in f:
    expanded+=len(z);assert expanded<=64*1024*1024
    yield z
  c=csv.DictReader(lines())
  assert set(c.fieldnames)=={"exchange","symbol","timestamp","local_timestamp","id","side","price","amount"}
  for z in c:
   assert z["exchange"]=="bybit"
   k=z["symbol"];symbols[k]+=1
   if k!="BTCUSD":continue
   x,y=int(z["local_timestamp"]),int(z["timestamp"]);i=z["id"]
   assert z["side"] in ("buy","sell","unknown")
   assert float(z["amount"])>0 and float(z["price"])>0
   counts["buy_short_liquidated"]+=z["side"]=="buy"
   counts["sell_long_liquidated"]+=z["side"]=="sell"
   counts["unknown_side"]+=z["side"]=="unknown"
   counts["empty_id"]+=not i
   counts["repeated_id"]+=bool(i) and i in ids
   if i:ids.add(i)
   counts["backwards_receive"]+=x<prev
   counts["coincident_receive"]+=x==prev
   counts["outside_receive_date"]+=not(start<=x<start+86400*S)
   counts["receive_equals_exchange"]+=x==y
   counts["receive_before_exchange"]+=x<y
   prev=x;t.append(x);sides.append(z["side"]);lat.append(x-y)
 assert t==sorted(t)
 bylag={}
 for lag in (300,10800):
  w=Counter()
  for h in range(4,24):
   end=start+(h*3600-lag)*S;lo=bisect_left(t,end-900*S);hi=bisect_left(t,end)
   z=Counter(sides[lo:hi]);a,b0=z["buy"],z["sell"]
   w["active"]+=hi>lo;w["long_most"]+=b0>a;w["short_most"]+=a>b0
   w["active_balanced_or_unknown"]+=hi>lo and a==b0
   w["observed_rows"]+=hi-lo
  bylag[lag]=w
 return dict(pinned_sha256=sha256(b).hexdigest(),counts=counts,all_rows=sum(symbols.values()),available_symbols=len(symbols),
             btcusd_rows=len(t),btcusdt_rows=symbols["BTCUSDT"],p99_receive_minus_exchange_us=sorted(lat)[int(.99*(len(lat)-1))] if lat else None,windows=bylag)
if __name__=="__main__":
 with ThreadPoolExecutor(max_workers=2) as ex: out=dict(zip(DATES,ex.map(one,DATES)))
 print(json.dumps(out,indent=2,sort_keys=True))
