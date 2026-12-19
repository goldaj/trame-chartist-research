from decimal import Decimal
from pathlib import Path
from datetime import datetime,UTC,date
import hashlib,json,sys
raw=Path(sys.argv[1]).read_bytes()
a=json.loads(raw,parse_float=Decimal)
assert isinstance(a,list)
p={}
for row in a:
 assert isinstance(row,list) and len(row)==6
 t,o,c,h,l,v=map(Decimal,row);assert t==int(t) and t%86400000==0
 day=datetime.fromtimestamp(int(t)//1000,UTC).date()
 assert date(2020,4,1)<=day<date(2022,1,1) and day not in p
 assert all(q.is_finite() for q in (o,c,h,l,v)) and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
 p[day]=(c,v)
assert list(p)==sorted(p)
from datetime import timedelta
one=timedelta(days=1)
res={}
for year,lo in [(2020,date(2020,4,1)),(2021,date(2021,1,1))]:
 q=[k for k in p if k.year==year];pairs=[k for k in q if k-one in p]
 expected=(date(year+1,1,1)-lo).days
 res[year]={"days":len(q),"expected":expected,"coverage":len(q)/expected,"trade_volume_positive_weekend":sum(k.weekday()>=5 and p[k][1]>0 for k in q),
  "consecutive_pairs":len(pairs),"equal_consecutive_closes":sum(p[k][0]==p[k-one][0] for k in pairs)}
print(json.dumps({"sha256":hashlib.sha256(raw).hexdigest(),"sufficient":all(r["coverage"]>=.99 for r in res.values()),"groups":res},indent=2))
