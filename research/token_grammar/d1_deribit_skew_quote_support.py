import csv,gzip
from collections import Counter
from datetime import datetime,timezone
from hashlib import sha256
import json
from urllib.parse import urlparse
from urllib.request import urlopen
S=1_000_000;DAY=86400*S
TAIL="/deribit/options_chain/2019/08/01/OPTIONS.csv.gz"
URL="https://datasets.tardis.dev/v1"+TAIL
class Capped:
 def __init__(self,r):
  self.r=r;self.n=0
 def read(self,s):
  if self.n+s>8*1024*1024:raise EOFError("compressed cap")
  b=self.r.read(s);self.n+=len(b);return b
def run():
 start=int(datetime(2019,8,1,tzinfo=timezone.utc).timestamp())*S
 end=start+900*S
 latest={}; c=Counter();prev=0;prefix=sha256();plain=0;finished=False
 with urlopen(URL,timeout=12) as res:
  u=urlparse(res.geturl())
  assert res.status==200 and u.scheme=="https" and (res.geturl()==URL or (u.hostname=="s3.us-east-1.wasabisys.com" and u.path.endswith(TAIL)))
  b=Capped(res)
  with gzip.GzipFile(fileobj=b) as fo:
   hdr=next(fo);cols=next(csv.reader([hdr.decode()]));prefix.update(hdr)
   required=("exchange","symbol","timestamp","local_timestamp","expiration","type","bid_iv","ask_iv","delta","mark_iv","bid_price","ask_price","bid_amount","ask_amount")
   assert set(required)<=set(cols)
   try:
    for line in fo:
     plain+=len(line)
     if plain>64*1024*1024:raise EOFError("decompressed cap")
     z=dict(zip(cols,next(csv.reader([line.decode()]))))
     t=int(z["local_timestamp"])
     if t>=end:
      finished=True;break
     assert start<=t and t>=prev and z["exchange"]=="deribit"
     prefix.update(line);prev=t;c["all_prefix_rows"]+=1
     if not z["symbol"].startswith("BTC-"):continue
     c["btc_prefix_rows"]+=1;c["receive_before_exchange"]+=int(z["timestamp"])>t
     if end-120*S<=t:latest[z["symbol"]]=z
   except EOFError as e:
    c["cap_or_eof"]=str(e)
 if not finished:return dict(qualified=False,counts=c,bytes_read=b.n,prefix_hash=prefix.hexdigest())
 mt={}
 for z in latest.values():
  x=int(z["expiration"]);side=z["type"]
  assert side in ("put","call")
  if not (14*DAY<=x-end<=45*DAY and z["delta"] and .15<=abs(float(z["delta"]))<=.35):continue
  if side not in mt.setdefault(x,{}):mt[x][side]=Counter()
  counter=mt[x][side];counter["candidates"]+=1
  val=lambda k:float(z[k]) if z[k] else 0.
  counter["mark"]+=val("mark_iv")>0
  counter["two_sided"]+=0<val("bid_iv")<=val("ask_iv") and 0<val("bid_price")<=val("ask_price") and min(val("bid_amount"),val("ask_amount"))>0
 return dict(qualified=True,counts=c,symbols_120s=len(latest),bytes_read=b.n,prefix_hash=prefix.hexdigest(),
             maturities={datetime.fromtimestamp(k/S,timezone.utc).isoformat():v for k,v in mt.items()},
             joint_live_expiries=sum(all(v.get(side,{}).get("two_sided",0)>0 for side in ("put","call")) for v in mt.values()),
             joint_mark_expiries=sum(all(v.get(side,{}).get("mark",0)>0 for side in ("put","call")) for v in mt.values()))
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
