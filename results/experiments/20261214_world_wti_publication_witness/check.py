import csv,sys,json,hashlib,re
from datetime import datetime,date,timedelta
from pathlib import Path
from decimal import Decimal
root=Path(sys.argv[1])
daily_path=Path(sys.argv[2])
assert hashlib.sha256(daily_path.read_bytes()).hexdigest()=='950b1d9f081fbc1a453a8bb0d03d2e4719d2a9063f70ab63e3e73d5f7bbf0944'
live={date.fromisoformat(r['observed_date']):Decimal(r['WTI_CUSHING_SPOT']) for r in csv.DictReader(daily_path.open()) if r['WTI_CUSHING_SPOT']}
out={}
for d in [22,29]:
 f=root/f'apr{d}-table11.csv'
 h=hashlib.sha256(f.read_bytes()).hexdigest()
 raws=list(csv.reader(f.open(encoding='latin-1')))
 ix=next(i for i,v in enumerate(raws) if len(v)==15 and v[0]=='STUB_1' and re.search(r'^Fri \d',v[3]))
 head=raws[ix];row=next(v for v in raws[ix+1:] if len(v)==len(head) and v[1].strip()=='WTI - Cushing')
 def parsed(x):return datetime.strptime('2020 '+x.split()[-1],'%Y %m/%d').date()
 vals={}
 for k,s in zip(head[5:],row[5:]):
  match=re.fullmatch(r'-?\d+(?:\.\d+)?',s.strip())
  if not match: continue
  vals[parsed(k)]=Decimal(s)
 rel=date(2020,4,d)
 assert len(vals)>=9 and max(vals)<rel
 out[d]=(rel,vals,h)
a,b=out[22],out[29]
both=set(a[1])&set(b[1]);new=set(b[1])-set(a[1])
s={}
for rel,v,h in out.values():
 assert all(k in live for k in v)
 s[str(rel)]={'sha256':h,'daily_observed':len(v),'last_observed':str(max(v)),
  'equal_current':sum(live[k]==x for k,x in v.items()),'sign_disagreement':sum((live[k]<0)!=(x<0) for k,x in v.items())}
print(json.dumps(dict(editions=s,common=len(both),revisions=sum(a[1][k]!=b[1][k] for k in both),
  newly_observed=len(new),new_lag_days=sorted((b[0]-k).days for k in new),first_negative_in_these_editions=min((str(rel) for rel,v,h in out.values() if any(x<0 for x in v.values())),default=None))))
