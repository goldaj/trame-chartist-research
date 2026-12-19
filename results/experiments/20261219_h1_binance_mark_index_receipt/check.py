import csv,gzip,sys
from bisect import bisect_left
from datetime import datetime,timezone
from decimal import Decimal
from pathlib import Path
p=Path(sys.argv[1]); H=3600000000
for m in ("01","09"):
 f=p/(m+".csv.gz")
 if not f.exists() or not f.stat().st_size: print(m,"absent"); continue
 with gzip.open(f,"rt") as z: rows=list(csv.DictReader(z))
 base=int(datetime(2021,int(m),1,tzinfo=timezone.utc).timestamp()*1e6)
 a=[]; meta=set(); absent=bad=local_out=event_out=neg=equal=0
 for i,r in enumerate(rows):
  meta.add((r["exchange"],r["symbol"]))
  t,l=int(r["timestamp"]),int(r["local_timestamp"])
  local_out+=not base<=l<base+24*H
  event_out+=not base<=t<base+24*H
  neg+=l<t;equal+=l==t
  mark,index=r["mark_price"],r["index_price"]
  ready=bool(mark and index)
  if not ready: absent+=1
  if ready and min(Decimal(mark),Decimal(index))<=0: bad+=1;ready=False
  if base<=l<base+24*H and base<=t<base+24*H and t<=l: a.append((t,l,i,ready,mark,index))
 assert meta=={("binance-futures","BTCUSDT")}
 def select(j):
  zs=sorted((r[j],r[2],r) for r in a); ts=[z[0] for z in zs]; out=[]
  for h in range(1,25):
   cutoff=base+h*H; idx=bisect_left(ts,cutoff)-1
   out.append(zs[idx][2] if idx>=0 and cutoff-ts[idx]<=60000000 and zs[idx][2][3] else None)
  return out
 x,y=select(1),select(0)
 sizes=[sum(z is not None for z in w) for w in (x,y)]
 changed=sum(a!=b for a,b in zip(x,y))
 early=sum(b is not None and b[1]>=base+h*H for h,b in enumerate(y,1))
 unchanged=sum(a[i][4:]==a[i-1][4:] for i in range(1,len(a)))
 print(m,len(rows),absent,bad,local_out,event_out,neg,equal,len(rows)-len({tuple(r.values()) for r in rows}),sizes,changed,early,unchanged)
