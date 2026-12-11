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
 t=array("q");valid=bytearray();okzero=bytearray();rat=array("d");c=Counter();prev=0;mb=0;hour=set();minute=set();months=Counter()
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
   t.append(x);okzero.append(good);valid.append(good and r!=0);rat.append(r if good else 0)
 assert c["rows"]==3390136 and not c["backwards"]
 gap=max(b-a for a,b in zip(t,t[1:]))
 def cover_prefix(values,typecode="q"):
  ps=array(typecode,[0])
  for i in range(len(t)-1):ps.append(ps[-1]+min(30,t[i+1]-t[i])*values[i])
  def at(x):
   j=bisect_right(t,x)-1
   return ps[j]+min(30,x-t[j])*values[j] if j>=0 else 0
  return at
 a,b,k=cover_prefix(valid),cover_prefix(okzero),cover_prefix(rat,"d")
 first,last=t[0],t[-1]
 hh=range(((first+11700+3599)//3600)*3600,(last//3600)*3600+1,3600)
 support={};reference={}
 for extra in (0,60,300):
  totals=Counter()
  for o in hh:
   windows=[]
   for lag in (300,10800):
    hi=o-lag-extra;lo=hi-900
    cov=a(hi)-a(lo);inc=b(hi)-b(lo);signed=k(hi)-k(lo)
    assert 0<=cov<=inc<=900 and abs(signed)<=cov+1e-8
    windows.append((cov>=810,inc>=810,(signed>0)-(signed<0),abs(signed)>900-cov+1e-8))
   totals["paired_with_zero"]+=all(x[1] for x in windows)
   if not all(x[0] for x in windows):continue
   totals["paired_strict"]+=1
   flip=windows[0][2]*windows[1][2]<0
   robust=all(x[3] for x in windows)
   totals["opposite_sign"]+=flip;totals["robust_both"]+=robust
   totals["opposite_and_robust"]+=flip and robust
   if extra==0:reference[o]=windows
   if o in reference:
    p=reference[o]
    totals["paired_to_reference"]+=1
    totals["fresh_changed_on_common"]+=p[0][2]!=windows[0][2]
    totals["lag_changed_on_common"]+=p[1][2]!=windows[1][2]
  support[extra]=totals
 assert 6414<=support[0]["paired_strict"]<=7082 and 7390<=support[0]["paired_with_zero"]<=7585
 return dict(n=len(hh),coverage=support,sha256=SHA,no_labels=True)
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
