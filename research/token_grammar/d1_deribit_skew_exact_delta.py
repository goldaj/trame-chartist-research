import csv,gzip
from collections import Counter
from datetime import datetime,timezone
from hashlib import sha256
import json
from urllib.parse import urlparse
from urllib.request import urlopen
S=1_000_000;DAY=86400*S
DATES=("2019-08-01","2020-03-01")
class Capped:
 def __init__(self,r):
  self.r=r;self.n=0
 def read(self,s):
  if self.n+s>8*1024*1024:raise EOFError("compressed cap")
  b=self.r.read(s);self.n+=len(b);return b
def run(day):
 tail='/deribit/options_chain/'+day.replace('-','/')+'/OPTIONS.csv.gz'
 url='https://datasets.tardis.dev/v1'+tail
 start=int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp())*S
 end=start+900*S
 latest={}; c=Counter();prev=0;prefix=sha256();plain=0;finished=False
 with urlopen(url,timeout=12) as res:
  u=urlparse(res.geturl())
  assert res.status==200 and u.scheme=="https" and (res.geturl()==url or (u.hostname=="s3.us-east-1.wasabisys.com" and u.path.endswith(tail)))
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
 if day=="2019-08-01":
  assert prefix.hexdigest()=="6c93ff5af5f80f1bfb07fa6c859ab4b0adf8a94a6891fe44004bcd74d1023c39"
 out={}
 def interpolate(z):
  a=[q for q in z if q[0]==.25]
  if a:return a[0][1:3]
  l=[q for q in z if q[0]<.25];r=[q for q in z if q[0]>.25]
  if not l or not r:return None
  lo=max(l,key=lambda x:(x[0],x[3]));hi=min(r,key=lambda x:(x[0],-x[3]))
  w=(.25-lo[0])/(hi[0]-lo[0]);return tuple((1-w)*lo[i]+w*hi[i] for i in (1,2))
 for age in (120,30):
  book={}
  for z in latest.values():
   t=int(z["local_timestamp"])
   if t<end-age*S:continue
   x=int(z["expiration"]);side=z["type"]
   if not (14*DAY<=x-end<=45*DAY and z["delta"] and .15<=abs(float(z["delta"]))<=.35):continue
   val=lambda k:float(z[k]) if z[k] else 0.
   two=0<val("bid_iv")<=val("ask_iv") and 0<val("bid_price")<=val("ask_price") and min(val("bid_amount"),val("ask_amount"))>0
   if two:
    book.setdefault(x,{"put":[],"call":[]})[side].append((abs(float(z["delta"])),val("bid_iv"),val("ask_iv"),t))
  summary={}
  for x,sides in book.items():
   a,p=interpolate(sides["call"]),interpolate(sides["put"])
   v="absent";mid=None
   if a and p:
    lo,hi=a[0]-p[1],a[1]-p[0];v="positive" if lo>0 else "negative" if hi<0 else "zero" if lo==hi==0 else "ambiguous"
    mid=(lo+hi>0)-(lo+hi<0)
   summary[datetime.fromtimestamp(x/S,timezone.utc).isoformat()]=dict(calls=len(sides["call"]),puts=len(sides["put"]),call_bracket=a is not None,put_bracket=p is not None,sign=v,mid_sign=mid)
  out[age]=summary
 return dict(qualified=True,counts=c,bytes_read=b.n,prefix_hash=prefix.hexdigest(),results=out)
if __name__=="__main__":
 from concurrent.futures import ThreadPoolExecutor
 with ThreadPoolExecutor(max_workers=2) as ex: out=dict(zip(DATES,ex.map(run,DATES)))
 print(json.dumps(out,indent=2,sort_keys=True))
