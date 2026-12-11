import csv,io,json,sys,zipfile,hashlib
from pathlib import Path
from datetime import datetime,timezone
from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor
P=Path(sys.argv[1]);H=3600_000
months=[f"2021-{m:02}" for m in range(1,13)]
def one(m):
 name=f"ZECUSDT-1h-{m}.zip"
 u="https://data.binance.vision/data/spot/monthly/klines/ZECUSDT/1h/"+name
 def request(extra,limit):
  with urlopen(u+extra,timeout=8) as r:
   assert r.geturl()==u+extra
   b=r.read(limit+1)
  assert len(b)<=limit
  return b
 try:
  k,n=request(".CHECKSUM",1024).decode().split()
  b=(P/name).read_bytes() if (P/name).exists() else request("",150_000);assert n.lstrip("*")==name and hashlib.sha256(b).hexdigest()==k
 except Exception as e:return (m,{"error":type(e).__name__},[])
 with zipfile.ZipFile(io.BytesIO(b)) as z:
  nm=name[:-4]+".csv";assert z.namelist()==[nm] and z.getinfo(nm).file_size<1_000_000
  with z.open(nm) as f:
   rows=[r for r in csv.reader(io.TextIOWrapper(f)) if r]
 times=[];quarantine=0
 for r in rows:
  a=int(r[0])
  if a%H or int(r[6])!=a+H-1 or datetime.fromtimestamp(a/1000,timezone.utc).strftime("%Y-%m")!=m:
   quarantine+=1;continue
  times.append(a)
 assert times==sorted(set(times))
 (P/name).write_bytes(b)
 return m,dict(rows=len(times),quarantined=quarantine,sha256=k),times
with ThreadPoolExecutor(max_workers=4) as ex: v=list(ex.map(one,months))
times=sorted(t for _,_,ts in v for t in ts); days={}
for t in times: days.setdefault(t//(24*H),[]).append(t)
good=sum(len(v)==24 and v==list(range(t*24*H,(t+1)*24*H,H)) for t,v in days.items())
print(json.dumps(dict(months={m:a for m,a,_ in v},h1=len(times),complete_d1_days=good)))
