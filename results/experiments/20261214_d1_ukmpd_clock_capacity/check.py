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
z=Path(sys.argv[2]);assert hashlib.sha256(z.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
a=np.load(z);t=a['t'];assert len(t)==1826 and max(t)<1640995200 and np.all(t%86400==0)
o=(t-86400).astype('datetime64[s]').astype('datetime64[D]');y=a['y'].astype(bool);p=a['additive']>a['prior'];e=p!=y
wt=np.where(y,50/sum(y),50/sum(~y));base=float(wt[~e].sum());assert abs(base-54.521)<.001
out={'n':len(t),'base':base,'arms':{}}
for tag,kind in [('announcement',True),('press',False),('union',None)]:
 D={np.datetime64(d.date(),'D') for d,k in rows if 2017<=d.year<=2021 and (kind is None or k==kind)}
 out['arms'][tag]={'events_days':len(D)}
 for days in (1,3):
  arms={}
  for offset in (0,-7,7,-14,14):
   V={d+np.timedelta64(k+offset,'D') for d in D for k in range(1,days+1)}
   mask=np.isin(o,np.array(sorted(V)))
   arms[offset]={'origins':int(mask.sum()),'errors':int(sum(mask&e)),'oracle':base+float(wt[mask&e].sum())}
  out['arms'][tag][days]=arms
print(json.dumps(out))
