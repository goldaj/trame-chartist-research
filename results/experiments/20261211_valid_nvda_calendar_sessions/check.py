from datetime import date, datetime, timedelta, timezone
from pathlib import Path
import json,sys,hashlib
from collections import Counter
T=timedelta(days=1)
def nth(y,m,w,n):
 d=date(y,m,1)
 return d+((w-d.weekday())%7+7*(n-1))*T
def obs(d,new=False):
 if d.weekday()==6:return d+T
 if d.weekday()==5 and not new:return d-T
 return d
def calendar(y):
 may=date(y,5,31)
 fri={2017:(4,14),2018:(3,30),2019:(4,19),2020:(4,10),2021:(4,2)}
 h={obs(date(y,1,1),True),nth(y,1,0,3),nth(y,2,0,3),
 date(y,*fri[y]),may-may.weekday()*T,obs(date(y,7,4)),
 nth(y,9,0,1),nth(y,11,3,4),obs(date(y,12,25)),date(2018,12,5)}
 d=date(y,1,1);out=set()
 while d.year==y:
  if d.weekday()<5 and d not in h:out.add(d)
  d+=T
 return out
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=="53942c4de983ec30c3f543bf0021702a367b3d11b281a6d784a32b6e193142c1"
q=json.loads(raw)["chart"]["result"][0]
days={datetime.fromtimestamp(t,timezone.utc).date() for t in q["timestamp"]}
expected=set.union(*(calendar(y) for y in range(2017,2022)))
fmt=lambda xs:[d.isoformat() for d in sorted(xs)]
s=sorted(days)
print(json.dumps(dict(n_observed=len(days),n_expected=len(expected),missing=fmt(expected-days),
 extra=fmt(days-expected),adjacency_days=dict(sorted(Counter((a-b).days for a,b in zip(s[1:],s)).items())),
 generic_federal_rule_disagreements={"2018-12-05":"closed","2021-06-18":"open","2021-12-31":"open"}),indent=2))
