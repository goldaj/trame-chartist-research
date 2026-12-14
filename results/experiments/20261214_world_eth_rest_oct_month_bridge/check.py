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
 for d in ('2019-08-01','2019-10-01'):
  n=744
  p=urlencode(dict(symbol='ETHUSDT',interval='1h',startTime=k(d),endTime=k(d)+n*H-1,limit=n))
  try:
   with urlopen('https://data-api.binance.vision/api/v3/klines?'+p,timeout=8) as r:
    (root/(d+'.json')).write_bytes(r.read())
  except OSError as e: print(d,str(e),file=sys.stderr)
with zipfile.ZipFile(archive) as z:
 candidate={int(r[0]):num(r) for r in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))) if r[0]!='open_time'}
pin,n=Path(str(archive)+'.CHECKSUM').read_text().split();assert n==archive.name and pin==hashlib.sha256(archive.read_bytes()).hexdigest()
out={}
for d in ('2019-08-01','2019-10-01'):
 f=root/(d+'.json')
 if not f.exists():out[d]={'received':False};continue
 raw=f.read_bytes(); a=json.loads(raw)
 assert isinstance(a,list) and 0<len(a)<=744 and all(len(r)==12 for r in a)
 valid=[]; rejected=[]
 expected=set(range(k(d),k(d)+744*H,H));opens=[r[0] for r in a]
 assert set(opens)<=expected and opens==sorted(set(opens))
 for r in a:
  t=r[0]
  if r[6]!=t+H-1:
   rejected.append({'open_utc':datetime.fromtimestamp(t/1000,timezone.utc).isoformat(),'close_delta_ms':r[6]-t})
   continue
  o,hi,lo,cl,v=[Decimal(str(x)) for x in r[1:6]]
  assert 0<lo<=min(o,cl)<=max(o,cl)<=hi and v>=0
  valid.append(r)
 eq={int(r[0]):num(r) for r in valid}
 common=set(eq)&set(candidate)
 matched=sum(eq[t]==candidate[t] for t in common)
 mismatches=[]
 for t in sorted(common):
  if eq[t]==candidate[t]:continue
  ar,rs=eq[t],candidate[t]
  mismatches.append({'open_utc':datetime.fromtimestamp(t/1000,timezone.utc).isoformat(),'different_columns':[i for i in range(11) if ar[i]!=rs[i]],'open_close_direction_equal':((ar[4]>ar[1])-(ar[4]<ar[1]))==((rs[4]>rs[1])-(rs[4]<rs[1]))})
 out[d]={'mismatches':mismatches if d[5:7]=='10' else None,'received':True,'valid':len(valid),'reported':len(a),'missing_opens':744-len(a),'rejected':rejected,
         'archive_rows':len(candidate) if d[5:7]=='10' else None,'common_zip':len(common) if d[5:7]=='10' else None,
         'matched_zip':matched if d[5:7]=='10' else None,'sha256':hashlib.sha256(raw).hexdigest(),'zip_sha256':pin if d[5:7]=='10' else None}
print(json.dumps(out))
