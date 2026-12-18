"""Fixed nominal-close event-capacity oracle; not a forecaster."""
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
 eligible=mask(footprint); all_=np.ones(n,dtype=bool); base=ba(pred,all_)
 rows={}
 for shift in (0,-7,-14):
  shifted={e+shift*86400 for e in footprint}; j=mask(shifted); m=j&(pred!=y)
  cap=ba(np.where(m,y,pred),all_)
  repairs_up=int((m&y).sum()); repairs_down=int((m&~y).sum())
  assert cap==base+50*(Fraction(repairs_up,int(y.sum()))+Fraction(repairs_down,int((~y).sum())))
  rows[str(shift)]={"covered":int(j.sum()),"clipped":len(shifted)-int(j.sum()),
    "overlap_with_primary":int((j&eligible).sum()),
    "covered_up":int((j&y).sum()),"covered_down":int((j&~y).sum()),
    "miss_up":repairs_up,"miss_down":repairs_down,"baseline_on_subset":float(ba(pred,j)),
    "oracle_full":float(cap)}
 out[tag]={"N":n,"up":int(y.sum()),"down":int((~y).sum()),"baseline_full":float(base),"windows":rows}
print(json.dumps(out,indent=2,sort_keys=True))

