from pathlib import Path
import csv,io,zipfile,sys,json,re,hashlib
from datetime import datetime,time,timezone
from zoneinfo import ZoneInfo
from datetime import date,timedelta
from decimal import Decimal
from collections import Counter,defaultdict
d,release,dst=map(Path,sys.argv[1:])
dates={date.fromisoformat(x) for x in re.findall(r'^\s*(\d{4}-\d{2}-\d{2})\s*$',release.read_text().split('Release Dates:')[-1],re.M) if x<'2022-01-01'}
assert len(dates)==175
data={}
pins={'batch040.zip': '00983f1bd9c2039ee13081959d78f48671fe23ee4729470b62d170e6e9882863', 'batch080.zip': '1bcd637b6542bc0846f35a6e136ae1ee47754c104c1844c2138aa1d9e51c9543', 'batch000.zip': '761d4371fbd895a699000176e5a744706d86afe6f5bd1da2dfbaeab44a24baed', 'batch120.zip': 'eb5bf8a7f256693963d1afc9cb959c9d556e3f5d1cd5bde14bb4a3150ab0d644', 'batch160.zip': 'b37acc9b7d71c375583bb50820652f1bac0e90a3f7f43618e02be4906585070e'}
assert {f.name for f in d.glob('batch*.zip')}==set(pins)
for f in sorted(d.glob('batch*.zip')):
 assert hashlib.sha256(f.read_bytes()).hexdigest()==pins[f.name]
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
assert set(data)==dates
NY=ZoneInfo('America/New_York')
def panel(data):
 first={};prev=None;rows={};held=None;held_at=None
 for v,z in sorted(data.items()):
  o=max(z);prior=o-timedelta(days=7)
  if prev is None:kind='start'
  elif o>prev[0]:kind='new'
  else:
   assert o==prev[0]
   kind='revision' if z[o]!=prev[1] else 'same'
  if o not in first:first[o]=(v,z[o])
  comp=None
  if kind=='new' and first[o][0]==v and (v-o).days==3 and prior in first and (first[prior][0]-prior).days==3:
   comp=z[o]-first[prior][1]
  mixed=(z[o]-z[prior]) if prior in z else None
  revision=(z[o]-prev[1]) if kind in ('revision','same') else None
  h=datetime.combine(v+timedelta(days=1),time(0),NY).astimezone(timezone.utc)
  day0=h.date() if h.hour==0 else h.date()+timedelta(days=1)
  if comp is not None:held=comp;held_at=h
  age=None if held_at is None else int((h-held_at).total_seconds())//3600
  rows[v]=(v,o,h.isoformat(),day0,kind,z[o],mixed,comp,revision,held,age)
  prev=(o,z[o])
 return rows
R=panel(data);D=sorted(data)
head=['edition','reference','available_h1_utc','first_j1_origin_utc','kind','level','mixed','equal_age','revision','last_equal_age','age_hours_at_edition']
test=0
for k in range(1,len(D)):
 pre={v:data[v] for v in D[:k]}
 base=panel(pre)
 assert base=={v:R[v] for v in D[:k]}
 v=D[k]
 bad={**pre,v:{o:x+100 for o,x in data[v].items()}}
 assert {o:t for o,t in panel(bad).items() if o!=v}==base
 test+=1
A=list(R.values());assert all(a[2]<b[2] and a[3]<=b[3] for a,b in zip(A,A[1:]))
assert all(v<o0 for v,o,h,o0,*_ in A)
assert not dst.exists()
with dst.open('x') as out:
 w=csv.writer(out);w.writerow(head);w.writerows(A)
S={}
for yr in (2020,2021):
 values=[a for a in A if a[0].year==yr]
 S[yr]=dict(types=Counter(a[4] for a in values),equal_age=sum(a[7] is not None for a in values),last_age_max_h=max(a[-1] for a in values if a[-1] is not None),guard_hours=Counter(a[2][11:13] for a in values),daily_additional_day=sum(a[3]==date.fromisoformat(a[2][:10])+timedelta(days=1) for a in values))
print(json.dumps(dict(summary=S,prefix_checks=test,output_sha256=hashlib.sha256(dst.read_bytes()).hexdigest())))
