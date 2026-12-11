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
def summarize(pairs):
 return dict(n=len(pairs),strict_opposite=sum(sign(fr[b]-fr[a])*sign(yu[b]-yu[a])<0 for a,b in pairs),
  sign_mismatches=sum(sign(fr[b]-fr[a])!=sign(yu[b]-yu[a]) for a,b in pairs),
  band_mismatches=sum(token(fr,a,b)!=token(yu,a,b) for a,b in pairs))
print(json.dumps(dict(fred_n=len(fr),yahoo_n=len(yu),shared_n=len(keys),fred_only=len(set(fr)-keys),yahoo_only=len(set(yu)-keys),
 all_pairs=summarize(pairs),by_year={y:summarize([(a,b) for a,b in pairs if b.startswith(y)]) for y in ("2017","2018","2019","2020","2021")},fred_sha256=hashlib.sha256(data).hexdigest()),indent=2))
