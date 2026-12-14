from pathlib import Path
import csv,io,zipfile,sys,json,re
from datetime import date,timedelta
from decimal import Decimal
from collections import Counter,defaultdict
d,release=map(Path,sys.argv[1:])
dates={date.fromisoformat(x) for x in re.findall(r'^\s*(\d{4}-\d{2}-\d{2})\s*$',release.read_text().split('Release Dates:')[-1],re.M) if x<'2022-01-01'}
assert len(dates)==175
data={}
for f in sorted(d.glob('batch*.zip')):
 with zipfile.ZipFile(f) as z:
  nm,=[n for n in z.namelist() if n.endswith('.csv')]
  a=csv.DictReader(io.TextIOWrapper(z.open(nm)))
  assert a.fieldnames[0]=='observation_date'
  ids={}
  for k in a.fieldnames[1:]:
   assert re.fullmatch(r'WEI_\d{8}',k)
   v=date(int(k[4:8]),int(k[8:10]),int(k[10:12]))
   assert v in dates and v not in data
   ids[k]=v;data[v]={}
  for row in a:
   o=date.fromisoformat(row['observation_date']);assert o.weekday()==5 and o.year<2022
   for k,v in ids.items():
    w=row[k].strip()
    if w not in ('','.'):
     assert o<v and o not in data[v]
     value=Decimal(w); assert value.is_finite()
     data[v][o]=value
assert data and all(data.values())
latest={v:max(z) for v,z in data.items()}
sign=lambda x:int(x>0)-int(x<0)
day=timedelta(days=7)
first={}
by=defaultdict(Counter)
full_order=sorted(dates)
for k,v in enumerate(full_order):
 if v not in data:continue
 read=data[v];o=latest[v]
 by[v.year]['editions']+=1
 if o not in first:first[o]=(v,read[o])
 p=full_order[k-1] if k else None
 if p in data and latest[p]==o:
  s=sign(read[o]-data[p][o])
  by[v.year][f'revision:{s}']+=1
 if first[o][0]!=v or (v-o).days!=3 or o-day not in first:continue
 prior,initial=first[o-day]
 if (prior-(o-day)).days!=3 or o-day not in read:continue
 if any(w not in data for w in full_order if prior<=w<=v):continue
 a,b=sign(read[o]-initial),sign(read[o]-read[o-day])
 c=by[v.year];c['compared']+=1
 c['strict_inversions']+=a*b<0;c['to_or_from_zero']+=a!=b and a*b==0
 c[f'first:{a}/mixed:{b}']+=1
print(json.dumps(dict(received=len(data),expected=len(dates),latest_weeks=len(first),summary=by)))
