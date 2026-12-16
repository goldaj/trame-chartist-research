from urllib.request import urlopen
from urllib.parse import urlencode
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from datetime import date,timedelta
from decimal import Decimal
import csv, json

dates=("2019-11-27","2020-03-16","2021-07-02")
sid="BAMLH0A0HYM2"
folder=Path("world_alfred_hy_oas_initial");folder.mkdir(exist_ok=True)
def get(pair):
 d,offset=pair; v=(date.fromisoformat(d)+timedelta(days=offset)).isoformat()
 filename=folder/f"{d}_{v}.csv"
 u="https://alfred.stlouisfed.org/graph/alfredgraph.csv?"+urlencode({"id":sid,"cosd":d,"coed":d,"vintage_date":v})
 try:
  if filename.exists():
   raw=filename.read_bytes()
  else:
   with urlopen(u,timeout=8) as r:
    assert r.status==200 and r.geturl()==u
    raw=r.read(32769)
  assert len(raw)<=32768
  rows=list(csv.reader(raw.decode().splitlines()))
  assert rows and len(rows[0])==2 and rows[0][0].lower() in ("date","observation_date")
  assert rows[0][1] in (sid+"_"+v.replace("-",""),sid+"_"+v)
  assert all(len(rr)==2 and rr[0]==d for rr in rows[1:])
  assert len(rows)<=2
  present=len(rows)==2 and rows[1][1].strip() not in ("",".")
  assert not present or Decimal(rows[1][1]).is_finite()
  filename.write_bytes(raw)
  return d,str(offset),dict(status="present" if present else "absent",vintage=v,sha256=sha256(raw).hexdigest())
 except Exception as e:
  return d,str(offset),dict(status="error",vintage=v,error=type(e).__name__,http=getattr(e,"code",None))
out={d:{} for d in dates}
with ThreadPoolExecutor(max_workers=3) as pool:
 for d,off,z in pool.map(get,((d,o) for d in dates for o in (0,1,2,7))):
  out[d][off]=z
print(json.dumps(out,indent=2))
