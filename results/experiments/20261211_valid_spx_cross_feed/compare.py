from urllib.request import urlopen
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
from decimal import Decimal
from pathlib import Path
import csv,io,sys,json,hashlib
url="https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500&cosd=2017-01-01&coed=2021-12-31"
path=Path(sys.argv[2])
if path.exists():data=path.read_bytes()
else:
 with urlopen(url,timeout=12) as r:
  data=r.read(200001);assert len(data)<=200000
 path.write_bytes(data)
fr0=list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))
assert len(fr0)>1000 and set(fr0[0])=={"observation_date","SP500"}
assert all("2017-01-01"<=x["observation_date"]<"2022-01-01" for x in fr0)
fr={x["observation_date"]:Decimal(x["SP500"]) for x in fr0 if x["SP500"] not in ("",".")}
data2=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(data2).hexdigest()=="40ace77e263699f096531e25f5dac59f6449764bd0683adf03c0772423fd3034"
q=json.loads(data2)["chart"]["result"][0]
yu={datetime.fromtimestamp(t,ZoneInfo("America/New_York")).date().isoformat():Decimal(str(v)) for t,v in zip(q["timestamp"],q["indicators"]["quote"][0]["close"],strict=True)}
keys=set(fr)&set(yu);assert keys and len(keys)>1000
dist=[abs(fr[k]-yu[k]) for k in keys]
ordered=sorted(keys)
def token(p,a,b):
 r=p[b]/p[a]-1
 return 1 if r>Decimal(".001") else -1 if r<Decimal("-.001") else 0
sign=lambda v:int(v>0)-int(v<0)
pairs=list(zip(ordered,ordered[1:]))
raw_sign_mismatches=sum(sign(fr[b]-fr[a])!=sign(yu[b]-yu[a]) for a,b in pairs)
flat_band_mismatches=sum(token(fr,a,b)!=token(yu,a,b) for a,b in pairs)
print(json.dumps(dict(raw_sign_mismatches=raw_sign_mismatches,flat_band_mismatches=flat_band_mismatches,paired_returns=len(pairs),fred_n=len(fr),yahoo_n=len(yu),shared_n=len(keys),fred_only=len(set(fr)-keys),yahoo_only=len(set(yu)-keys),within_001=sum(d<=Decimal(".01") for d in dist),max_abs_difference=float(max(dist)),fred_sha256=hashlib.sha256(data).hexdigest()),indent=2))
