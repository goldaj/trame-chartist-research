import csv, io, json, re, sys, zipfile
from datetime import date
from decimal import Decimal
from pathlib import Path
archive, release=map(Path,sys.argv[1:])
def dt(x): return date.fromisoformat(x)
dates=[('2020-04-21','2020-04-23'),('2021-07-27','2021-07-29'),('2021-11-23','2021-11-24'),('2021-11-09','2021-11-12')]
expected=sorted({y for x in dates for y in x})
assert all(v in re.findall(r'^\s*(\d{4}-\d{2}-\d{2})\s*$',release.read_text().split('Release Dates:')[-1],re.M) for v in expected)
keys={v:'WEI_'+v.replace('-','') for v in expected}
with zipfile.ZipFile(archive) as z:
 f,=[n for n in z.namelist() if n.endswith('.csv')]
 rr=csv.DictReader(io.TextIOWrapper(z.open(f)))
 assert rr.fieldnames==['observation_date',*keys.values()]
 data={v:{} for v in expected}
 for r in rr:
  o=dt(r['observation_date']);assert o.weekday()==5 and o.year<2022
  for v,k in keys.items():
   val=r[k].strip()
   if val not in ('.',''):
    assert o<dt(v) and o not in data[v]
    data[v][o]=Decimal(val)
out=[]
for d,e in dates:
 a,b=data[d],data[e]
 i,j=max(a),max(b)
 out.append(dict(first=d,second=e,first_ref=str(i),second_ref=str(j),lags=[(dt(d)-i).days,(dt(e)-j).days],prior_ref_revised=i in b and a[i]!=b[i],shared_revisions=sum(a[k]!=b[k] for k in a.keys() & b.keys())))
print(json.dumps(out))
