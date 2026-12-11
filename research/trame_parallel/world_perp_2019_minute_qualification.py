import json
from pathlib import Path
from hashlib import sha256
from urllib.error import URLError
from research.trame_parallel.world_perp_spot_minute_same_cutoff import load,fetch,BASE
mo='2019-11'
p=Path('perp_minute_nov')/f'BTCUSDT-1m-{mo}.zip';q=p.with_suffix('.zip.CHECKSUM')
if not(p.exists() and q.exists()):
  try:
    x,y=fetch(BASE+p.name,4*1024*1024),fetch(BASE+q.name,2000)
  except URLError as e:
    print(json.dumps({'month':mo,'status':getattr(e,'code',None),'reason':str(e.reason)}))
    raise SystemExit(0)
  assert sha256(x).hexdigest()==y.decode().split()[0]
  p.write_bytes(x);q.write_bytes(y)
a,A=load(Path('binance_minute_5'),mo);b,B=load(p.parent,mo)
import numpy as np
x=np.intersect1d(A[0],B[0],assume_unique=True)
print(json.dumps(dict(month=mo,spot=a,perpetual=b,shared_minutes=len(x),calendar_minutes=43200,qualification_only=True),sort_keys=True))
