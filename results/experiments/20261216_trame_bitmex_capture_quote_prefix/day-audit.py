import csv, gzip, hashlib, json, statistics, sys, itertools
from decimal import Decimal
from pathlib import Path
day=1635724800000000
extent=3600*10**6
f=Path(sys.argv[1]);buf=f.read_bytes();assert len(buf)==10051442
def q(z):
 a,b,c,d=Decimal(z[6]),z[7],Decimal(z[5]),z[4]
 return (a,int(b),c,int(d)) if 0<a<=c and b and d else None
def e(a,b):
 return (b[1] if b[0]>=a[0] else 0)-(a[1] if b[0]<=a[0] else 0)-(b[3] if b[2]<=a[2] else 0)+(a[3] if b[2]>=a[2] else 0)
counts=[0]*24;flow=[[0]*3 for _ in range(24)];prior=None;lt=None;he=None;diff=0;bad=0;tie=0;rev=0;n=0
with gzip.open(f,'rt',newline='') as h:
 rr=csv.reader(h);assert next(rr)==['exchange','symbol','timestamp','local_timestamp','ask_amount','ask_price','bid_price','bid_amount']
 for z in rr:
  assert z[:2]==['bitmex','XBTUSD'];t,l=int(z[2]),int(z[3]);i,j=divmod(l-day,extent);assert 0<=i<24
  diff+=t!=l;tie+=lt==l;rev+=lt is not None and lt>l;n+=1
  row=q(z)
  if row is None:bad+=1;prior=None;he=None
  else:
   counts[i]+=1
   if he==i and prior is not None:
    v=e(prior,row)
    for k,m in enumerate([0,60,300]):
     if j<extent-m*10**6:flow[i][k]+=v
   prior=row;he=i
  lt=l
sign=lambda x:(x>0)-(x<0)
fli=[sum(sign(a[0])!=sign(a[k]) for a in flow) for k in (1,2)]
print(json.dumps(dict(sha256=hashlib.sha256(buf).hexdigest(),rows=n,clock_fields_unequal=diff,adjacent_local_ties=tie,backwards=rev,invalid=bad,occupied_hours=sum(bool(x) for x in counts),fewest_quotes_per_hour=min(counts),most_quotes_per_hour=max(counts),sign_disagreement_vs_full=dict(one_min=fli[0],five_min=fli[1]),zero_hours=[sum(x[k]==0 for x in flow) for k in range(3)]),indent=2))
