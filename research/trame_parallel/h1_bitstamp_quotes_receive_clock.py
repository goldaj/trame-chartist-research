import csv,gzip,hashlib,io,json,sys
from collections import Counter
from datetime import datetime,timezone
from pathlib import Path
from urllib.request import urlopen,Request
from urllib.error import URLError
from urllib.parse import urlparse
BASE="https://datasets.tardis.dev/v1/bitstamp/quotes/"
DAYS=("2020-11-01","2021-11-01")
HDR={"exchange","symbol","timestamp","local_timestamp","ask_amount","ask_price","bid_price","bid_amount"}
CAP=12*1024*1024
def inspect(path,day):
 d=int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp()*1e6)
 h=hashlib.sha256(path.read_bytes()).hexdigest();c=Counter();minute=set();valid_minute=set();prev=0;lats=[]
 with gzip.open(path,"rb") as f:
  lines=iter(f)
  field=next(lines).decode().strip().split(",")
  assert len(field)==len(HDR) and set(field)==HDR
  nbytes=0
  for line in lines:
   nbytes+=len(line);assert nbytes<300_000_000
   row=next(csv.reader([line.decode()]));assert len(row)==len(field)
   r=dict(zip(field,row));assert r["exchange"]=="bitstamp" and r["symbol"]=="BTCUSD"
   a,b=float(r["ask_price"]),float(r["bid_price"])
   v,w=float(r["ask_amount"]),float(r["bid_amount"])
   t,ex=int(r["local_timestamp"]),int(r["timestamp"])
   c["rows"]+=1;c["receive_backwards"]+=t<prev;c["receive_equal"]+=t==prev;prev=t
   c["negative_latency"]+=t<ex;c["zero_size"]+=not(v>0 and w>0)
   c["crossed_or_locked"]+=b>=a
   inside=d<=t<d+86400000000;c["outside_receive_day"]+=not inside
   if inside:
    j=(t-d)//60000000;minute.add(j)
    if 0<b<a and min(v,w)>0:valid_minute.add(j)
   lats.append(t-ex)
 assert c["rows"]>0
 lats.sort()
 return dict(sha256=h,bytes=path.stat().st_size,receive_minutes=len(minute),valid_receive_minutes=len(valid_minute),latency_us_p50=lats[len(lats)//2],latency_us_p99=lats[int(.99*(len(lats)-1))],header=field,counts=c)
def run(f):
 f.mkdir(exist_ok=True)
 out={}
 for day in DAYS:
  p=f/(day+".csv.gz");url=BASE+day.replace("-","/")+"/BTCUSD.csv.gz"
  try:
   if not p.exists():
    with urlopen(Request(url,headers={"User-Agent":"TRAME research public data"}),timeout=10) as r:
     final=urlparse(r.geturl())
     suffix="/bitstamp/quotes/"+day.replace("-","/")+"/BTCUSD.csv.gz"
     allowed=r.status==200 and final.scheme=="https" and (r.geturl()==url or (final.hostname=="s3.us-east-1.wasabisys.com" and final.path.endswith(suffix)))
     if not allowed:
      out[day]=dict(status=r.status,redirect_host=final.hostname,path=final.path,raw_not_read=True);continue
     raw=r.read(CAP+1)
    if len(raw)>CAP:out[day]={"error":"compressed_size_cap"};continue
    p.write_bytes(raw)
   out[day]=inspect(p,day)
  except (URLError,TimeoutError) as e:
   out[day]={"status":getattr(e,"code",None),"reason":str(getattr(e,"reason",e))}
 return out
if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
