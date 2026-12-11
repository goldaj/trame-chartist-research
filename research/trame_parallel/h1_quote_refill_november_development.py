import csv,gzip,json,sys
from bisect import bisect_left
from datetime import datetime,timezone
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from statistics import median
S=1000000;AGE=30*S
PIN={"2020-11-01":"738baf3e990bf46c91a54ef8a3806f7323016f9421a1aca9915bc0a313049eac","2021-11-01":"48ee6b97d4dc57d69ca22803be3ef73d6f8f0fd625f4ecddd7dcdb3c95155e45"}
def events(rows,same):
 p0=q0=prevt=None; pending=None;out=[]
 for t,p,q in rows:
  if pending is not None:
   a,ap,sz=pending
   if t>a+AGE:out.append((a+AGE,2));pending=None
   elif p is None or(same and p!=ap):out.append((t,1));pending=None
   elif q>=sz:out.append((t,0));pending=None
  if p is not None and pending is None and p0 is not None and t-prevt<=AGE and (not same or p==p0) and q*2<=q0:
   pending=(t,p,q0);out.append((t,3))
  p0,q0,prevt=p,q,t
 return out
def window(ev,a,b,k):
 e=[x for x,v in ev if v==k];return bisect_left(e,b)-bisect_left(e,a)
def run(f):
 out={}
 for day,pin in PIN.items():
  path=f/(day+'.csv.gz');assert sha256(path.read_bytes()).hexdigest()==pin
  seq=[[],[]]
  with gzip.open(path,'rt') as fd:
   for z in csv.DictReader(fd):
    t=int(z['local_timestamp']);b,a,p,q=[Decimal(z[k]) for k in ('bid_price','ask_price','bid_amount','ask_amount')]
    ok=0<b<a and min(p,q)>0
    seq[0].append((t,b if ok else None,p));seq[1].append((t,a if ok else None,q))
  times=[r[0] for r in seq[0]]
  begin=int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp()*S)
  assert times==sorted(times) and min(times)>=begin and max(times)<begin+86400*S
  rr,nn=([events(z,mode) for z in seq] for mode in (True,False))
  diag={}
  for lag in (300,10800):
   vals=[]
   for h in range(4,24):
    b=begin+(3600*h-lag)*S;a=b-900*S
    k=bisect_left(times,b)
    if h==4:
     assert all(window(ev,a,b,0)==window(events(s[:k],True),a,b,0) for ev,s in zip(rr,seq))
    qty=[[window(e,a,b,j) for e in rr] for j in range(4)];na=[window(e,a,b,0) for e in nn]
    vals.append((qty,na,k-bisect_left(times,a)))
   diag[lag]=dict(windows=len(vals),median_messages=median(v[2] for v in vals),sides_with_refill=[sum(v[0][0][i]>0 for v in vals) for i in range(2)],
        totals_by_notice={k:[sum(v[0][j][i] for v in vals) for i in range(2)] for j,k in enumerate(('refill','price_censor','expired','armed'))},
        naive_refills=[sum(v[1][i] for v in vals) for i in range(2)],
        different_counts=sum(v[0][0]!=v[1] for v in vals),net_refill_bids=sum(v[0][0][0]>v[0][0][1] for v in vals),
        net_refill_asks=sum(v[0][0][0]<v[0][0][1] for v in vals))
  out[day]=diag
 return dict(pins=PIN,ndates=2,no_labels=True,diagnostics=out)
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
