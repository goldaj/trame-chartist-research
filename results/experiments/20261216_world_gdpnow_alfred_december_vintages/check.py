from urllib.request import urlopen,Request
from urllib.parse import urlencode
from pathlib import Path
from hashlib import sha256
from datetime import date
import csv,sys,io,json,decimal
out=Path(sys.argv[1])
base="https://alfred.stlouisfed.org/graph/alfredgraph.csv?"
days=["2021-12-01","2021-12-07","2021-12-16","2021-12-23"]
ans={};prev=None
for d in days:
 try:
  with urlopen(Request(base+urlencode(dict(id="GDPNOW",cosd="2021-07-01",coed="2021-10-01",vintage_date=d)),headers={"Accept":"text/csv"}),timeout=7) as h:
   status=h.status;payload=h.read(30000)
  q=csv.reader(io.StringIO(payload.decode("utf-8-sig"))); header=next(q)
  if len(header)!=2 or header[1]!="GDPNOW_"+d.replace("-",""):raise ValueError("unverified_vintage_header")
  rows=list(q)
  if not rows or any(len(e)!=2 or e[0] not in ("2021-07-01","2021-10-01") for e in rows):raise ValueError("unverified_quarters")
  data={a:decimal.Decimal(b) for a,b in rows if b not in ("",".")}
  assert all(x.is_finite() for x in data.values())
  now=data.get("2021-10-01")
  ans[d]=dict(status=status,row_count=len(data),sha256=sha256(payload).hexdigest(),prev_diff=str(now-prev) if now is not None and prev is not None else None)
  if now is not None:prev=now
  (out/(d+".csv")).write_bytes(payload)
 except Exception as e:
  ans[d]={"status":getattr(e,"code",None),"error":str(e) if isinstance(e,ValueError) else type(e).__name__}
print(json.dumps(ans,indent=2))
