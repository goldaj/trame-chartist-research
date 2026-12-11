from pathlib import Path
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
from decimal import Decimal
import sys,json,hashlib
# Reference input: JSON pairs [date ISO, positive close], local and not distributed.
spot={d:Decimal(str(v)) for d,v in json.loads(Path(sys.argv[1]).read_text())}
assert all("2017-01-01"<=d<"2022-01-01" and v>0 for d,v in spot.items())
raw=Path(sys.argv[2]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=="2a9942fd2f11748cc56002a9e85374f93cb30a2b000954d8b8bed8e47c73239c"
q=json.loads(raw)["chart"]["result"][0]
tz=ZoneInfo(q["meta"]["exchangeTimezoneName"])
o,h,l,c=(q["indicators"]["quote"][0][k] for k in ("open","high","low","close"))
future={}
for t,a,b,e,f in zip(q["timestamp"],o,h,l,c,strict=True):
 if not all(x is not None for x in (a,b,e,f)) or not 0<e<=min(a,f)<=max(a,f)<=b:continue
 key=datetime.fromtimestamp(t,tz).date().isoformat()
 if min(spot)<=key<=max(spot):future[key]=Decimal(str(f))
def pairs(data):
 s=sorted(data)
 return set(zip(s,s[1:]))
p=sorted(pairs(spot)&pairs(future))
def sign(x):return int(x>0)-int(x<0)
def token(p,a,b):
 r=p[b]/p[a]-1
 return 1 if r>Decimal(".001") else -1 if r<Decimal("-.001") else 0
print(json.dumps(dict(reference_n=len(spot),future_n=len(future),paired_returns=len(p),paired_dates=len(set(spot)&set(future)),
 strict_opposite=sum(sign(spot[b]-spot[a])*sign(future[b]-future[a])<0 for a,b in p),
 differing_band=sum(token(spot,a,b)!=token(future,a,b) for a,b in p),
 start=min(spot),end=max(spot)),indent=2))
