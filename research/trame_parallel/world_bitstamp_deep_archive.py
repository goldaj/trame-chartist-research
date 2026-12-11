import csv,gzip,json,sys
from array import array
from bisect import bisect_right
from collections import Counter
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
URL="https://bitcoinpricedata.com/data/v1.0/bayesdata_bitstamp.csv.gz"
SHA="0ecd5502a5f0f332869b0b9baebeee604202a769bb4bd4e284cfba82c899d0c1"
CAP=20*1024*1024
def inspect(path):
 t=array("q");valid=bytearray();okzero=bytearray();c=Counter();prev=0;mb=0;hour=set();minute=set();months=Counter()
 with gzip.open(path,"rt",newline="") as fd:
  def lines():
   nonlocal mb
   for z in fd:
    mb+=len(z);assert mb<=256*1024*1024
    yield z
  reader=csv.reader(lines());hdr=next(reader);assert set(hdr)=={"dateline","last_trade","current_bid","current_ask","book_ratio"}
  ix=[hdr.index(z) for z in ("dateline","last_trade","current_bid","current_ask","book_ratio")]
  mo=""
  for row in reader:
   x=int(row[ix[0]]);p,b,a,r=(float(row[k]) for k in ix[1:])
   c["rows"]+=1;c["duplicates"]+=x==prev;c["backwards"]+=x<prev
   assert -1<=r<=1
   good=0<b<a and p>0
   c["invalid_spread_or_price"]+=not good;c["ambiguous_zero"]+=r==0
   if x//3600 not in hour:
    mo=datetime.fromtimestamp(x,timezone.utc).strftime("%Y-%m")
   months[mo]+=1;hour.add(x//3600);minute.add(x//60);prev=x
   t.append(x);okzero.append(good);valid.append(good and r!=0)
 assert c["rows"]==3390136 and not c["backwards"]
 gap=max(b-a for a,b in zip(t,t[1:]))
 def cover_prefix(values):
  ps=array("q",[0])
  for i in range(len(t)-1):ps.append(ps[-1]+min(30,t[i+1]-t[i])*values[i])
  def at(x):
   j=bisect_right(t,x)-1
   return ps[j]+min(30,x-t[j])*values[j] if j>=0 else 0
  return at
 a,b=cover_prefix(valid),cover_prefix(okzero)
 first,last=t[0],t[-1]
 hh=range(((first+11700+3599)//3600)*3600,(last//3600)*3600+1,3600)
 support={}
 for lag in (300,10800):
  acc=Counter()
  for o in hh:
   hi=o-lag;lo=hi-900
   bot=a(hi)-a(lo);top=b(hi)-b(lo)
   assert 0<=bot<=top<=900
   acc["strict_90"]+=bot>=810;acc["with_zero_90"]+=top>=810;acc["windows"]+=1
  support[lag]=acc
 return dict(counts=c,first_utc=datetime.fromtimestamp(first,timezone.utc).isoformat(),last_utc=datetime.fromtimestamp(last,timezone.utc).isoformat(),
  months=months,observed_hours=len(hour),observed_minutes=len(minute),longest_gap_sec=gap,coverage=support,sha256=SHA)
if __name__=="__main__":
 p=Path(sys.argv[1])
 if not p.exists():
  with urlopen(URL,timeout=12) as res:
   assert res.geturl()==URL
   blob=res.read(CAP+1)
  assert len(blob)<=CAP and sha256(blob).hexdigest()==SHA
  p.write_bytes(blob)
 assert sha256(p.read_bytes()).hexdigest()==SHA
 print(json.dumps(inspect(p),sort_keys=True,indent=2))
