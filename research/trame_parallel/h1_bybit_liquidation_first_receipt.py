import csv,gzip,io,json
from bisect import bisect_left
from collections import Counter
from datetime import datetime,timezone
from hashlib import sha256
from urllib.parse import urlparse
from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor
PINS={"2021-05-01":"035445abf4c59ed5b1434c790fcbb5446ccff06fbcd99cec5ff786f8a44e1c1d","2021-09-01":"d5a92c5dffe82b4f111b0a0ff267f5174fb5625e3525851b1ca53018843b58ec"}
S=1_000_000; CAP=8*1024*1024
def classify(rows,start):
 seen={};strict=[];unique=[];raw=[];changed={k:set() for k in ("side","timestamp","size","price")}
 for t,e,i,side,size,p in rows:
  raw.append((t,side)); rec=(side,e,size,p)
  if i not in seen:
   seen[i]=rec;unique.append((t,side,t-e))
   if t<=e+60*S and start+300*S<=e<=t:
    strict.append((t,side))
  else:
   for k,(a,b) in zip(changed,zip(rec,seen[i])):
    if a!=b:changed[k].add(i)
 return raw,unique,strict,{k:len(v) for k,v in changed.items()}
def features(raw,start):
 ts=[v[0] for v in raw]; assert ts==sorted(ts)
 out={}
 for lag in (300,10800):
  cases=[]
  for h in range(4,24):
   end=start+(h*3600-lag)*S;lo=bisect_left(ts,end-900*S);hi=bisect_left(ts,end)
   w=Counter(z[1] for z in raw[lo:hi]);cases.append(dict(n=hi-lo,sign=(w["buy"]>w["sell"])-(w["buy"]<w["sell"])))
  out[lag]=cases
 return out
def one(day):
 tail="/bybit/liquidations/"+day.replace("-","/")+"/PERPETUALS.csv.gz"
 url="https://datasets.tardis.dev/v1"+tail
 with urlopen(url,timeout=10) as r:
  f=urlparse(r.geturl())
  assert r.status==200 and f.scheme=="https" and (r.geturl()==url or (f.hostname=="s3.us-east-1.wasabisys.com" and f.path.endswith(tail)))
  b=r.read(CAP+1)
 assert len(b)<=CAP and sha256(b).hexdigest()==PINS[day]
 start=int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp())*S
 rows=[];expanded=0
 with gzip.open(io.BytesIO(b),"rt") as f:
  def lines():
   nonlocal expanded
   for z in f:
    expanded+=len(z);assert expanded<=64*1024*1024
    yield z
  for x in csv.DictReader(lines()):
   if x["symbol"]!="BTCUSD":continue
   assert x["exchange"]=="bybit" and x["id"]
   rows.append((int(x["local_timestamp"]),int(x["timestamp"]),x["id"],x["side"],x["amount"],x["price"]))
 raw,one,strict,changed=classify(rows,start)
 last=start+(23*3600-300)*S
 assert [x for x in strict if x[0]<last]==classify([x for x in rows if x[0]<last],start)[2]
 out={}
 f0,f1,f2=[features(x,start) for x in (raw,one,strict)]
 for lag in (300,10800):
  a,b,c=f0[lag],f1[lag],f2[lag]
  out[lag]=dict(active=[sum(z["n"]>0 for z in p) for p in (a,b,c)],matched_after_fresh_cut=sum(x["n"]>0 and y["n"]>0 for x,y in zip(c,f2[10800 if lag==300 else 300])),
                raw_vs_unique_sign_changes=sum(x["sign"]!=y["sign"] for x,y in zip(a,b)),
                unique_vs_fresh_sign_changes=sum(x["sign"]!=y["sign"] for x,y in zip(b,c)),
                event_count=[sum(z["n"] for z in p) for p in (a,b,c)])
 ages=sorted(x[2] for x in one)
 return dict(rows=len(raw),unique=len(one),strict=len(strict),changed_ids=changed,first_seen_delay_us_p99=ages[int(.99*(len(ages)-1))],by_lag=out,sha256=PINS[day])
if __name__=="__main__":
 with ThreadPoolExecutor(max_workers=2) as ex: out=dict(zip(PINS,ex.map(one,PINS)))
 print(json.dumps(out,indent=2,sort_keys=True))
