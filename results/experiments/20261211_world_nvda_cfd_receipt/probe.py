from urllib.request import urlopen
from datetime import datetime,timezone
from pathlib import Path
import math,struct,lzma,hashlib,sys,json
from concurrent.futures import ThreadPoolExecutor
P=Path(sys.argv[1]);P.mkdir(exist_ok=True,parents=True)
base="https://www.dukascopy.com/datafeed/NVDAUSUSD/2021/06/"
def one(d):
 u=base+f"{d}/BID_candles_min_1.bi5"
 f=P/f"2021-07-{d}.bi5"
 if not f.exists():
  with urlopen(u,timeout=15) as r:
   assert r.geturl()==u
   raw=r.read(100_001)
  assert len(raw)<=100_000
  f.write_bytes(raw)
 raw=f.read_bytes();p=lzma.LZMADecompressor()
 b=p.decompress(raw,max_length=100_000)
 assert p.eof and not p.unused_data and len(b)%24==0
 rows=list(struct.iter_unpack(">5If",b))
 keys=[x[0] for x in rows]
 assert len(keys)==len(set(keys)) and keys==sorted(keys) and all(0<=x<86400 and x%60==0 for x in keys)
 a={t:(o,c,lo,hi) for t,o,c,lo,hi,v in rows if 48600<=t<72000 and math.isfinite(v) and v>0}
 assert all(0<lo<=min(o,c)<=max(o,c)<=hi for o,c,lo,hi in a.values())
 return d,hashlib.sha256(raw).hexdigest(),a
with ThreadPoolExecutor(max_workers=2) as ex: a,b=list(ex.map(one,[19,20]))
assert a[2] and b[2]
g=b[2][min(b[2])][0]/a[2][max(a[2])][1]
print(json.dumps(dict(bid=True,days=[dict(day=d,sha256=h,n=len(x),first=min(x),last=max(x)) for d,h,x in (a,b)],ratio_at_reopen=g,ratio_times4=4*g),indent=2))
