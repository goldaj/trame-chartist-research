import json,csv,io,zipfile
from hashlib import sha256
from datetime import datetime,timezone
from urllib.error import URLError
from research.trame_parallel.world_perp_spot_minute_same_cutoff import fetch,BASE
def run():
  out={}
  for day in ('2019-11-01','2019-11-30','2020-11-01'):
    url=BASE.replace('/monthly/','/daily/')+f'BTCUSDT-1m-{day}.zip'
    try:
      a=fetch(url,350000);b=fetch(url+'.CHECKSUM',2000)
    except URLError as e:
      out[day]=dict(status=getattr(e,'code',None),reason=str(e.reason));continue
    s=sha256(a).hexdigest();assert s==b.decode().split()[0]
    with zipfile.ZipFile(io.BytesIO(a)) as z:
      assert len(z.namelist())==1
      rows=[p for p in csv.reader(z.read(z.namelist()[0]).decode().splitlines()) if p and p[0].isdigit()]
    d=int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp()*1000)
    assert all(len(p)==12 and d<=int(p[0])<d+86400000 and int(p[0])%60000==0 and int(p[6])==int(p[0])+59999 for p in rows)
    out[day]=dict(status=200,sha256=s,rows=len(rows))
  print(json.dumps(out,sort_keys=True))
if __name__=='__main__':run()
