from datetime import datetime,timezone
from decimal import Decimal
from pathlib import Path
import csv,hashlib,io,json,sys,zipfile
from urllib.request import urlopen
from urllib.parse import urlencode
root=Path(sys.argv[1]);archive=Path(sys.argv[2]); H=3600000
def num(r):return tuple(Decimal(str(x)) for x in r[:11])
def k(d):return int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp()*1000)
if '--fetch' in sys.argv:
 for d in ('2019-12-13','2019-06-01'):
  n=720 if d=='2019-06-01' else 24
  p=urlencode(dict(symbol='ETHUSDT',interval='1h',startTime=k(d),endTime=k(d)+n*H-1,limit=n))
  try:
   with urlopen('https://data-api.binance.vision/api/v3/klines?'+p,timeout=8) as r:
    (root/(d+'.json')).write_bytes(r.read())
  except OSError as e: print(d,str(e),file=sys.stderr)
with zipfile.ZipFile(archive) as z:
 candidate={int(r[0]):num(r) for r in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))) if r[0]!='open_time'}
pin,n=Path(str(archive)+'.CHECKSUM').read_text().split();assert n==archive.name and pin==hashlib.sha256(archive.read_bytes()).hexdigest()
out={}
for d in ('2019-12-13','2019-06-01'):
 f=root/(d+'.json')
 if not f.exists():out[d]={'received':False};continue
 raw=f.read_bytes(); a=json.loads(raw)
 assert isinstance(a,list) and len(a)==(720 if d=='2019-06-01' else 24) and all(len(r)==12 for r in a)
 valid=[]; rejected=[]
 for i,r in enumerate(a):
  t=k(d)+i*H
  assert t==r[0]
  if r[6]!=t+H-1:
   rejected.append({'open_utc':datetime.fromtimestamp(t/1000,timezone.utc).isoformat(),'close_delta_ms':r[6]-t})
   continue
  o,hi,lo,cl,v=[Decimal(str(x)) for x in r[1:6]]
  assert 0<lo<=min(o,cl)<=max(o,cl)<=hi and v>=0
  valid.append(r)
 if d=='2019-06-01':
  old=(root/'2019-06-05.json').read_bytes()
  assert hashlib.sha256(old).hexdigest()=='5cae8198f7ca0e06562437fb915204694ba7ff4dc0c53e117e4beac72bb9a053'
  old=json.loads(old); overlap={int(r[0]):num(r) for r in valid}
  out['june_repeat']={'old':len(old),'repeat_exact':sum(overlap.get(int(r[0]))==num(r) for r in old)}
 matched=sum(int(r[0]) in candidate and num(r)==candidate[int(r[0])] for r in a)
 out[d]={'received':True,'valid':len(valid),'reported':len(a),'rejected':rejected,'matched_zip':matched if d[5:7]=='12' else None,'sha256':hashlib.sha256(raw).hexdigest()}
print(json.dumps(out))
