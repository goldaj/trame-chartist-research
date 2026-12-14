from datetime import datetime,timezone,timedelta
from zoneinfo import ZoneInfo
from pathlib import Path
import openpyxl,sys,hashlib,zipfile,io,csv,json
from collections import Counter
root=Path(sys.argv[1]);p=Path(sys.argv[2])
assert hashlib.sha256(p.read_bytes()).hexdigest()=='e05353caf126dd3c599ff66aa85d5fae2883ad2d40bfcfa6af3233adc694ec0e'
w=openpyxl.load_workbook(p,read_only=True,data_only=True)
assert "All datetimes are reported in GMT" in w['readme']['A2'].value
sh=w['surprises'];assert next(sh.values)[:2]==('Datetime','isMPC')
events=[]
for t,mpc in sh.iter_rows(min_row=2,max_col=2,values_only=True):
 if t is None:continue
 if t.year>=2022:break
 if t.year>=2020:events.append((t.replace(tzinfo=timezone.utc),mpc))
out={};EST=timezone(timedelta(hours=-5));London=ZoneInfo('Europe/London')
for yr,h in [(2020,'07ad9524551d1b5bc617cd6971e5a6f38156f92e7046fa368abd22cbe7d9a044'),(2021,'5ce226e9e1cabcb8d3cab7d5c64135da2c864b0d79a559c8a08c6e1e3d47866e')]:
 f=root/f'GBPUSD-M1-{yr}.zip';assert hashlib.sha256(f.read_bytes()).hexdigest()==h
 earliest=int(datetime(yr,1,1,tzinfo=timezone.utc).timestamp());stop=int(datetime(yr+1,1,1,tzinfo=timezone.utc).timestamp())
 minutes={};dupes=0;excluded=0;last=0
 with zipfile.ZipFile(f) as z:
  assert z.testzip() is None
  with z.open(f'DAT_ASCII_GBPUSD_M1_{yr}.csv') as g:
   for row in csv.reader(io.TextIOWrapper(g),delimiter=';'):
    assert len(row)==6
    t=int(datetime.strptime(row[0],'%Y%m%d %H%M%S').replace(tzinfo=EST).timestamp())
    if not earliest<=t<stop:excluded+=1;continue
    assert t%60==0
    if t in minutes:
     assert tuple(row[1:])==minutes[t];dupes+=1;continue
    assert t>last;last=t;minutes[t]=tuple(row[1:])
 h1=Counter(t//3600 for t in minutes)
 assert min(h1)>=earliest//3600 and max(h1)<stop//3600
 r={'sha256':h,'unique_min':len(minutes),'exact_duplicates':dupes,'outside_utc_year':excluded,'utc_hours_with_any':len(h1),'utc_hours_full':sum(q==60 for q in h1.values()),'events':[]}
 for t,mpc in events:
  if t.year!=yr:continue
  x=int(t.timestamp());delta=30 if mpc else 75
  miss=sum(x+i*60 not in minutes for i in range(-20,delta))
  row={'day':str(t.date()),'mpc':mpc,'missing':miss,'window_min':20+delta}
  if mpc:
   z=t.astimezone(London).replace(hour=12,minute=0,second=0,microsecond=0)
   y=int(z.timestamp());row['vs_noon_minutes']=(x-y)//60
   row['noon_missing']=sum(y+i*60 not in minutes for i in range(-20,30))
  r['events'].append(row)
 out[yr]=r
print(json.dumps(out))
