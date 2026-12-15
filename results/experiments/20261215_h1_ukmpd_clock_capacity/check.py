from datetime import datetime,timedelta
from collections import Counter
import openpyxl,sys,hashlib,json
from pathlib import Path
p=Path(sys.argv[1]);sha=hashlib.sha256(p.read_bytes()).hexdigest()
assert sha=='e05353caf126dd3c599ff66aa85d5fae2883ad2d40bfcfa6af3233adc694ec0e'
w=openpyxl.load_workbook(p,read_only=True,data_only=True)
assert "All datetimes are reported in GMT" in w['readme']['A2'].value
sh=w['surprises'];assert next(sh.values)[:2]==('Datetime','isMPC')
cut=datetime(2022,1,1);rows=[];cc=Counter();mat=Counter(); focus={}
expected={'2020-03-11','2020-03-19','2020-03-26','2020-08-06','2020-11-05'}
for d,is_mpc in sh.iter_rows(min_row=2,max_col=2,values_only=True):
 if d is None:continue
 assert isinstance(d,datetime) and isinstance(is_mpc,bool)
 if d>=cut:break
 rows.append((d,is_mpc))
 cc[f'{d.year}-{int(is_mpc)}']+=1
 day=d.date().isoformat()
 if day in expected:
  # Lower bound from publication plus the paper's measurement interval, not actual receipt.
  focus.setdefault(day,[]).append(dict(is_mpc=is_mpc, time=d.strftime('%H:%M'),mechanical=(d+timedelta(minutes=30 if is_mpc else 75)).strftime('%H:%M')))
for d,m in rows:mat[d.date()]|=1 if m else 2
assert len(set(rows))==len(rows)
import numpy as np
from datetime import timezone
z=Path(sys.argv[2]);assert hashlib.sha256(z.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
a=np.load(z);t=a['t'];assert len(t)==43800 and max(t)<1640995200 and np.all(t%3600==0)
o=t-3600;y=a['y'].astype(bool);p0=a['cut']>a['prior'];e=p0!=y
wt=np.where(y,50/sum(y),50/sum(~y));base=float(wt[~e].sum());assert abs(base-55.714)<.001
out={'n':len(t),'base':base,'arms':{}}
for tag,kind in [('announcement',True),('press',False),('union',None)]:
 D={(int(d.replace(tzinfo=timezone.utc).timestamp()),k) for d,k in rows if 2017<=d.year<=2021 and (kind is None or k==kind)}
 out['arms'][tag]={'events':len(D)}
 for hours in (3,12,24):
  arms={}
  for offset,label in [(0,'lower_bound'),(-7,'minus_week'),(7,'plus_week'),(0,'start_event_naive')]:
   guessed=label=='start_event_naive'
   V={((x+(0 if guessed else (1800 if k else 4500)))//3600+j+24*offset)*3600 for x,k in D for j in (range(0,hours) if guessed else range(1,1+hours))}
   mask=np.isin(o,np.array(sorted(V)))
   arms[label]={'origins':int(mask.sum()),'errors':int(sum(mask&e)),'oracle':base+float(wt[mask&e].sum())}
  out['arms'][tag][hours]=arms
print(json.dumps(out))
