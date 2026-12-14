import sys,json,hashlib
from pathlib import Path
from decimal import Decimal as D
from datetime import datetime
prev=None;out=[]
for d,name,n in [(sys.argv[1],'2019-09-26',48),(sys.argv[2],'2019-09-28',72)]:
 p=Path(d)/f'{name}.json';b=p.read_bytes();sha=hashlib.sha256(b).hexdigest();r=json.loads(b)
 day=int(datetime.fromisoformat(name+'T00:00:00+00:00').timestamp())*1000
 assert len(r)==n and all(int(x[0])==day+3600000*j and int(x[6])-int(x[0])==3599999 for j,x in enumerate(r))
 if prev is not None:assert int(r[0][0])-prev==1
 prev=int(r[-1][6])
 signs=[0,0,0]
 for x in r:
  o,hi,lo,c=map(D,x[1:5]);assert 0<lo<=min(o,c)<=max(o,c)<=hi
  signs[int(c>o)-int(c<o)+1]+=1
 out.append(dict(start=name,sha=sha,rows=n,signs=signs))
assert 1569888000000-prev==1
print(json.dumps(dict(pages=out,hours=sum(x['rows'] for x in out),distance_to_october_utc_start_ms=1,sept24_status='no complete payload')))
