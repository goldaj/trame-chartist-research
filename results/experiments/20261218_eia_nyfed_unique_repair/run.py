"""Incremental calendar edit-capacity oracle; not a forecaster."""
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from zoneinfo import ZoneInfo
import json
import sys
import numpy as np

FIXTURES=(
 ("spring20","6729110898772475cc01321b8e095f7b5da25f77a26574222ee69c4886d130ef",111),
 ("autumn20","11695b2e025135fc7080c2b3250af911ea79d037c5741d7b8d3283bad2c92c29",18),
 ("spring21","96950ef8d21dd1e3fa27b7e5143cc7079edb867a0810071071d63cff1d74c18b",18),
 ("late21","bf1b12e2f5fb5a9a018df06dffdf99d78b92047662641a89b2faedbd1ffc69f7",20),
)
paths=list(map(Path,sys.argv[1:]))
assert len(paths)==6
events=[]
for (_,digest,n),f in zip(FIXTURES,paths[2:]):
 b=f.read_bytes(); assert sha256(b).hexdigest()==digest
 a=json.loads(b)["treasury"]["auctions"]; assert len(a)==n
 for row in a:
  assert row["auctionStatus"]=="Results"
  t=datetime.fromisoformat(row["operationDate"]+" "+row["closeTime"]).replace(tzinfo=ZoneInfo("America/New_York"))
  assert 2020<=t.year<=2021
  events.append(int(t.timestamp()))
assert len(events)==167
start=int(datetime(2020,1,1,tzinfo=timezone.utc).timestamp())
stop=int(datetime(2022,1,1,tzinfo=timezone.utc).timestamp())
EIA_DATES="2020-01-03 2020-01-08 2020-01-15 2020-01-23 2020-01-29 2020-02-05 2020-02-12 2020-02-20 2020-02-26 2020-03-04 2020-03-11 2020-03-18 2020-03-25 2020-04-01 2020-04-08 2020-04-15 2020-04-22 2020-04-29 2020-05-06 2020-05-13 2020-05-20 2020-05-28 2020-06-03 2020-06-10 2020-06-17 2020-06-24 2020-07-01 2020-07-08 2020-07-15 2020-07-22 2020-07-29 2020-08-05 2020-08-12 2020-08-19 2020-08-26 2020-09-02 2020-09-10 2020-09-16 2020-09-23 2020-09-30 2020-10-07 2020-10-15 2020-10-21 2020-10-28 2020-11-04 2020-11-12 2020-11-18 2020-11-25 2020-12-02 2020-12-09 2020-12-16 2020-12-23 2020-12-30 2021-01-06 2021-01-13 2021-01-22 2021-01-27 2021-02-03 2021-02-10 2021-02-18 2021-02-24 2021-03-03 2021-03-10 2021-03-17 2021-03-24 2021-03-31 2021-04-07 2021-04-14 2021-04-21 2021-04-28 2021-05-05 2021-05-12 2021-05-19 2021-05-26 2021-06-03 2021-06-09 2021-06-16 2021-06-23 2021-06-30 2021-07-08 2021-07-14 2021-07-21 2021-07-28 2021-08-04 2021-08-11 2021-08-18 2021-08-25 2021-09-01 2021-09-09 2021-09-15 2021-09-22 2021-09-29 2021-10-06 2021-10-14 2021-10-20 2021-10-27 2021-11-03 2021-11-10 2021-11-17 2021-11-24 2021-12-01 2021-12-08 2021-12-15 2021-12-22 2021-12-29".split()
assert len(set(EIA_DATES))==105
out={}
for tag,h,n,field,p in zip(("H+1","J+1"),(3600,86400),(17520,731),("cut","additive"),paths[:2]):
 with np.load(p,allow_pickle=False) as z:
  assert int(z["t"].max())<stop
  hh=sha256()
  if tag=="H+1": hh.update(p.read_bytes())
  else:
   for k in z.files: hh.update(k.encode()); hh.update(z[k].tobytes())
  assert hh.hexdigest()==("a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01" if tag=="H+1" else "9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0")
  keep=z["t"]>=start
  closes=z["t"][keep]
  grid=np.arange(start,stop,h)
  if tag=="H+1":
   first_missing=int(datetime(2020,4,25,22,tzinfo=timezone.utc).timestamp())
   grid=grid[(grid<first_missing)|(grid>=first_missing+24*3600)]
  assert len(closes)==n and np.array_equal(closes,grid)
  y=z["y"][keep]; pred=z[field][keep]>z["prior"][keep]
 origin=closes-h
 footprint={(e//h+1+j)*h for e in events for j in range(6 if h==3600 else 1)}
 def ba(pred,inside):
  yy=[inside&y,inside&~y]
  return 50*sum(Fraction(int(((pred==y)&j).sum()),int(j.sum())) for j in yy)
 def mask(S): return np.isin(origin,sorted(S))
 all_=np.ones(n,dtype=bool); base=ba(pred,all_)
 eia_start=[int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp())+30*3600 for d in EIA_DATES]
 eia=mask({((t+h-1)//h+j)*h for t in eia_start for j in range(6 if h==3600 else 1)})
 assert int(eia.sum())==(630 if h==3600 else 104)
 def score(j):
  m=j&(pred!=y)
  return {"origins":int(j.sum()),"miss_up":int((m&y).sum()),"miss_down":int((m&~y).sum()),"cap":float(ba(np.where(m,y,pred),all_))}
 rows={}
 for shift in (0,-7,-14):
  ny=mask({e+shift*86400 for e in footprint})
  uni=score(eia|ny); extra=score(ny&~eia); E=score(eia)
  assert abs(uni["cap"]-E["cap"]-extra["cap"]+float(base))<1e-10
  assert uni["origins"]==E["origins"]+extra["origins"]
  rows[str(shift)]={"eia":E,"nyfed":score(ny),"union":uni,"nyfed_outside_eia":extra,"overlap":score(eia&ny)}
 out[tag]={"baseline":float(base),"n":n,"rows":rows}
print(json.dumps(out,indent=2,sort_keys=True))
