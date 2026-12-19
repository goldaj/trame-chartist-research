import csv, hashlib, io, sys, zipfile
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path
p=Path(sys.argv[1])
for d in ("2020-02-03","2021-01-04","2021-12-06"):
 f=p/f"BTCUSDT-1h-{d}.zip"
 if not f.exists():
  print(d,"archive absent");continue
 sha=hashlib.sha256(f.read_bytes()).hexdigest()
 c=f.with_suffix(".zip.CHECKSUM")
 ok=c.exists() and c.read_text().split()[0]==sha
 with zipfile.ZipFile(f) as z:
  assert len(z.namelist())==1 and z.testzip() is None
  rows=list(csv.reader(io.StringIO(z.read(z.namelist()[0]).decode())))
  head=() if rows[0][0].isdigit() else tuple(rows.pop(0))
  rows=[r for r in rows if r]
  g=int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp()*1000)
  opens=[int(r[0]) for r in rows]
  expect=set(range(g,g+86400000,3600000))
  offsets={int(r[6])-int(r[0]) for r in rows}
  bad=sum(not (Decimal(r[3])<=min(Decimal(r[1]),Decimal(r[4]))<=max(Decimal(r[1]),Decimal(r[4]))<=Decimal(r[2])) for r in rows)
  print(d,sha,ok,len(rows),len(expect-set(opens)),len(opens)-len(set(opens)),len(set(opens)-expect),sorted(offsets),bad,head)
