import sys,json,hashlib
from pathlib import Path
from decimal import Decimal as D
p=Path(sys.argv[1]);h=hashlib.sha256(p.read_bytes()).hexdigest();r=json.loads(p.read_bytes())
assert h=='4f78b86e89ba71e93a793dcaf4df18b077f6f8d6c70090fc17c78e418d3a78ec' and len(r)==72
assert all(int(x[0])==1569628800000+3600000*j and int(x[6])-int(x[0])==3599999 for j,x in enumerate(r))
signs=[0,0,0]
for x in r:
 o,hi,lo,c=map(D,x[1:5]);assert 0<lo<=min(o,c)<=max(o,c)<=hi
 signs[int(c>o)-int(c<o)+1]+=1
print(json.dumps(dict(sha=h,rows=72,first_open=r[0][0],last_close=r[-1][6],distance_to_october_utc_start_ms=1569888000000-r[-1][6],signs=signs,attempt_sept24={'exit':28,'status':0,'bytes':0})))
