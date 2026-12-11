"""Paired refill comparison with fixed (side, receive timestamp) episodes."""
import csv,gzip,json,sys
from bisect import bisect_left
from collections import Counter
from datetime import datetime,timezone
from decimal import Decimal
from pathlib import Path
from research.trame_parallel import valid_quote_refill_equal_age as eq

def matched(a,b):
 keys=a.keys() & b.keys()
 n=len(keys)
 transitions=Counter((a[k],b[k]) for k in keys)
 def bounds(d):
  c=Counter(d[k] for k in keys)
  return [c["refill"]/n,(c["refill"]+c["unknown"])/n] if n else [None,None]
 same=sum(x==y for x,y in transitions.elements())
 assert sum(transitions.values())==n
 return dict(n_common=n,only_30=len(a)-n,only_5=len(b)-n,same=same,
             transitions={x+"->"+y:nv for (x,y),nv in transitions.items()},
             bounds_30=bounds(a),bounds_5=bounds(b))
def run(root):
 eq.check()
 assert matched({1:"refill",2:"unknown"},{1:"unknown",3:"displaced"})["bounds_5"]==[0,1]
 inputs=eq.raw.run(root)
 out={}
 for day,pin in eq.PIN.items():
  assert inputs[day]["sha256"]==pin and inputs[day]["counts"]["receive_backwards"]==0
  with gzip.open(root/(day+".csv.gz"),"rt") as f:
   seq=[[],[]]
   for r in csv.DictReader(f):
    b,a,p,q=[Decimal(r[k]) for k in ("bid_price","ask_price","bid_amount","ask_amount")]
    t=int(r["local_timestamp"]);ok=0<b<a and min(p,q)>0
    seq[0].append((t,b if ok else None,p));seq[1].append((t,a if ok else None,q))
  start=int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp())*eq.S
  limits=[start+(h*3600-300)*eq.S for h in range(4,24)]
  levels={g:{} for g in (30,5)}
  for i,side in enumerate(seq):
   ts=[x[0] for x in side]
   for b in limits:
    a=b-900*eq.S
    prefix=side[:bisect_left(ts,b)]
    for g,d in levels.items():
     for t,res in eq.parse(prefix,g*eq.S,b):
      if a<=t and t+eq.AGE<b:
       assert (i,t) not in d
       d[i,t]=res
  out[day]=matched(levels[30],levels[5])
 return dict(no_labels=True,pins=eq.PIN,by_day=out)
if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
