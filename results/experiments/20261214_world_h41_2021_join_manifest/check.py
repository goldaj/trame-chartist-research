import csv,sys,hashlib,json
from pathlib import Path
from collections import Counter
from datetime import datetime,timedelta
from zoneinfo import ZoneInfo
N=ZoneInfo('America/New_York')
Z=ZoneInfo('UTC')
F=('reserve_bank_credit','reverse_repo_total','tga','reserve_balances')
edition={};hashes=[]
for file in sys.argv[1:]:
 p=Path(file);hashes.append([p.name,hashlib.sha256(p.read_bytes()).hexdigest()])
 for r in csv.DictReader(open(p)):
  if r['field'] not in F:continue
  k=r['archive']
  a=edition.setdefault(k,dict(stamp=r['release_utc_scheduled'],evidence=r.get('release_clock_evidence','not_separately_tagged'),v={}))
  assert a['stamp']==r['release_utc_scheduled'] and r['field'] not in a['v']
  a['v'][r['field']]=tuple(int(r[f]) for f in ('weekly_average_usd_mn','weekly_change_usd_mn','wednesday_usd_mn'))
assert len(edition)==52 and len(hashes)==12
counts=Counter();sign=Counter();prev=None
writer=csv.writer(sys.stdout,lineterminator='\n');writer.writerow(['archive','time_evidence','release_utc_scheduled','first_H1_after_expected','first_J1_after_bound'])
for k,a in sorted(edition.items()):
 day=datetime.strptime(k,'%Y%m%d').replace(tzinfo=N)
 assert day.year==2021 and set(a['v'])==set(F)
 if a['stamp']:
  m=datetime.fromisoformat(a['stamp']);loc=m.astimezone(N)
  assert (loc.date(),loc.hour,loc.minute)==(day.date(),16,30)
  h1=m.replace(minute=0,second=0)+timedelta(hours=1)
 else:
  assert a['evidence']=='date_only'
  m=(day+timedelta(days=1)).astimezone(Z); h1=None
 d1=m.replace(hour=0,minute=0,second=0)+timedelta(days=1)
 assert d1.year==2021
 writer.writerow([k,a['evidence'],a['stamp'],h1.isoformat() if h1 else '',d1.isoformat()])
 counts['J1']+=1;counts['H1_expected']+=h1 is not None
 if prev:
  for f,(x,d,y) in a['v'].items():
   assert x-prev['v'][f][0]==d
   counts['adjacent_checks']+=1
   sign[f]+=d*(y-prev['v'][f][2])<0
 prev=a
print(json.dumps(dict(counts=counts,sign=sign,hashes=hashes)),file=sys.stderr)
