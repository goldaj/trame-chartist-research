import csv,gzip,json,sys
from itertools import groupby
from collections import Counter
from datetime import datetime,timezone
from decimal import Decimal
from pathlib import Path
from research.trame_parallel import h1_bitstamp_quotes_receive_clock as raw
S=1_000_000
AGE=30*S
PIN={"2020-11-01":"738baf3e990bf46c91a54ef8a3806f7323016f9421a1aca9915bc0a313049eac","2021-11-01":"48ee6b97d4dc57d69ca22803be3ef73d6f8f0fd625f4ecddd7dcdb3c95155e45"}
def parse(seq,gap,stop):
 prev=arm=None
 for t,group in groupby(seq,key=lambda x:x[0]):
  if t>=stop:break
  packet=list(group)
  p,q=packet[0][1:]
  sure=len(packet)==1 and p is not None
  if arm is not None:
   a,ap,base=arm
   if prev is None or t-prev[0]>gap: result="unknown"
   elif t==a+AGE:result="unknown"
   elif t>a+AGE:result="expired"
   elif not sure:result="unknown"
   elif p!=ap:result="displaced"
   elif q>=base:result="refill"
   else:result=None
   if result:
    yield a,result
    arm=None
  if sure and prev is not None and arm is None:
   t0,p0,q0=prev
   if t-t0<=gap and p==p0 and 2*q<=q0:
    arm=(t,p,q0)
  prev=(t,p,q) if sure else None
 if arm is not None:yield arm[0],"unknown"
def check():
 b=[(0,100,100),(S,100,40)]
 assert list(parse(b+[(4*S,101,50),(7*S,100,100)],30*S,20*S))==[(S,"displaced")]
 assert list(parse(b+[(4*S,100,100),(4*S,101,40)],30*S,20*S))==[(S,"unknown")]
 assert list(parse(b+[(7*S,100,100)],30*S,7*S))==[(S,"unknown")]
 assert list(parse(b+[(31*S,100,100)],30*S,40*S))==[(S,"unknown")]
def run(root):
 check()
 inputs=raw.run(root)
 out={}
 for day,pin in PIN.items():
  assert inputs[day]["sha256"]==pin and inputs[day]["counts"]["receive_backwards"]==0
  with gzip.open(root/(day+".csv.gz"),"rt") as f:
   seq=[[],[]]
   for r in csv.DictReader(f):
    b,a,p,q=[Decimal(r[k]) for k in ("bid_price","ask_price","bid_amount","ask_amount")]
    t=int(r["local_timestamp"]);ok=0<b<a and min(p,q)>0
    seq[0].append((t,b if ok else None,p));seq[1].append((t,a if ok else None,q))
  start=int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp())*S
  limits=[start+(h*3600-300)*S for h in range(4,24)]
  counts={}
  for gap in (30,5):
   both=[]
   for side in seq:
    from bisect import bisect_left
    ts=[x[0] for x in side]; c=Counter()
    for b in limits:
     a=b-900*S
     # Parse the prefix since UTC midnight to handle episodes crossing the start.
     for t,res in parse(side[:bisect_left(ts,b)],gap*S,b):
      if a<=t and t+AGE<b:c[res]+=1
    n=sum(c.values())
    both.append(dict(n=n,counts=c,lo=c["refill"]/n if n else None,hi=(c["refill"]+c["unknown"])/n if n else None))
   counts[gap]=both
  out[day]=counts
 return dict(pins=PIN,validations=out,no_labels=True)
if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
