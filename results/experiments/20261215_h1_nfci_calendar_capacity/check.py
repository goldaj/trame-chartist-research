from datetime import date, datetime, time, timedelta, timezone
from collections import Counter
from pathlib import Path
from zoneinfo import ZoneInfo
import hashlib, json, re, sys
low, high = date(2017,1,1), date(2022,1,1)
raw = Path(sys.argv[1]).read_bytes()
tail = raw.decode().split('Release Dates:',1)[1]
days = [d for m in re.finditer(r'^\s*(201[789]|202[01])-\d\d-\d\d\s*$',tail,re.M) if low <= (d:=date.fromisoformat(m.group().strip())) < high]
assert days==sorted(set(days))
ny=ZoneInfo('America/New_York')
def utc(d):
 return datetime.combine(d,time(8,30),ny).astimezone(timezone.utc)
assert utc(date(2020,3,4)).hour==13 and utc(date(2020,3,11)).hour==12

import numpy as np
assert hashlib.sha256('\n'.join(map(str,days)).encode()).hexdigest()=='15889a5de0eb93ff9d35270bc150029e71d9364810be14c2a2582d165f2d847d'
pred=Path(sys.argv[2]);assert hashlib.sha256(pred.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
j=np.load(pred);t=j['t'];o=t-3600
assert len(o)==43800 and np.all(np.diff(o)>0) and np.all(o%3600==0) and int(max(t))<1640995200
assert all(d.weekday() in (2,3) for d in days)
p=np.array([int(utc(d).timestamp()) for d in days])
w=np.array([int(utc(d-timedelta(days=d.weekday()-2)).timestamp()) for d in days])
y=j['y'].astype(bool); base=j['cut']>j['prior']; err=base!=y
wt=np.where(y,50/sum(y),50/sum(~y)); score=float(wt[~err].sum())
out={"total":len(t),"base":score,"editions":len(p),"windows":{}}
assert np.all((p-w==0)|(p-w==86400))
for k in (3,12,24):
 for arm,b in [('actual',p),('plus24',p+86400),('wed_forced',w)]:
  st=(b//3600+1)*3600
  activated=st[:,None]+3600*np.arange(k)[None,:]
  m=np.isin(o,activated.ravel())
  premature=int(sum(np.isin(o,activated[activated<p[:,None]])))
  A=float(wt[err&m].sum())
  out['windows'][f'{k}h_{arm}']={'n':int(sum(m)),'errors':int(sum(err&m)),'premature':premature,'capacity_pp':A,'oracle':score+A,'half_weight':score+A/2,'needed_capacity_frac':(60-score)/A if A else None}
print(json.dumps(out,indent=2))
