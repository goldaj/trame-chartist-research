from urllib.request import urlopen
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
from decimal import Decimal
from pathlib import Path
import csv,io,sys,json,hashlib
url="https://fred.stlouisfed.org/graph/fredgraph.csv?id=DCOILBRENTEU&cosd=2017-01-01&coed=2021-12-31"
path=Path(sys.argv[2])
if path.exists():data=path.read_bytes()
else:
 with urlopen(url,timeout=12) as r:
  data=r.read(200001);assert len(data)<=200000
 path.write_bytes(data)
fr0=list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))
assert len(fr0)>1000 and set(fr0[0])=={"observation_date","DCOILBRENTEU"}
assert all("2017-01-01"<=x["observation_date"]<"2022-01-01" for x in fr0)
fr={x["observation_date"]:Decimal(x["DCOILBRENTEU"]) for x in fr0 if x["DCOILBRENTEU"] not in ("",".")}
data2=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(data2).hexdigest()=="fafcfc31f8cf09d77f9d7d418aa4662621c24b692392a9ae6a1d61cf9a7c697f"
q=json.loads(data2)["chart"]["result"][0]
yu={datetime.fromtimestamp(t,ZoneInfo("America/New_York")).date().isoformat():Decimal(str(v)) for t,v in zip(q["timestamp"],q["indicators"]["quote"][0]["close"],strict=True)}
keys=set(fr)&set(yu);assert keys and len(keys)>1000

fkeys=sorted(fr);ykeys=sorted(yu)
fadj=set(zip(fkeys,fkeys[1:]));yadj=set(zip(ykeys,ykeys[1:]));pairs=sorted(fadj&yadj)
def sign(x):return int(x>0)-int(x<0)
def token(p,a,b):
 r=p[b]/p[a]-1
 return 1 if r>Decimal(".001") else -1 if r<Decimal("-.001") else 0
assert all(x>0 for x in [*fr.values(),*yu.values()])

from collections import Counter
assert hashlib.sha256(data).hexdigest()=="71c5209eb0e8c07383aa882fd40346f8100ba6379f24786cf29158872e8679fe"
out={}
for i in range(1,len(pairs)-1):
 a,b=pairs[i];prev=pairs[i-1];after=pairs[i+1]
 if prev[1]!=a or after[0]!=b:continue
 y=b[:4]
 f=sign(fr[b]-fr[a])
 side=[sign(yu[q]-yu[p]) for p,q in (prev,(a,b),after)]
 z=out.setdefault(y,Counter())
 z["n"]+=1
 for k,v in zip(("future_prior","same_dates","future_next"),side):
  z[k]+=int(f*v<0)
total=sum(out.values(),Counter())
print(json.dumps(dict(by_year=out,total=total),indent=2))
