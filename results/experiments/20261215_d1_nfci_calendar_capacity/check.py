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
pred=Path(sys.argv[2]);assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(pred);t=j['t'];o=t-86400
assert len(o)==1826 and np.all(np.diff(o)>0) and np.all(o%86400==0) and int(max(t))<1640995200
assert all(utc(d).hour in (12,13) and utc(d).minute==30 for d in days)
# First midnight strictly AFTER the theoretical release timestamp.
a=np.array([(int(utc(d).timestamp())//86400+1)*86400 for d in days])
assert np.all(a>np.array([int(utc(d).timestamp()) for d in days]))
y=j['y'].astype(bool); base=j['additive']>j['prior']; err=base!=y
wt=np.where(y,50/sum(y),50/sum(~y)); score=float(wt[~err].sum())
out={"total":len(t),"base":score,"editions":len(a),"swings":{}}
for k in (1,2,3):
 ref=np.isin(o,np.concatenate([a+i*86400 for i in range(k)]))
 for offset in (-2,0,2):
  b=a+offset*86400;m=np.isin(o,np.concatenate([b+i*86400 for i in range(k)]))
  A=float(wt[err&m].sum())
  out["swings"][f'{k}d_{offset:+d}']={'n':int(sum(m)),'errors':int(sum(err&m)),'overlap_true':int(sum(m&ref)),'capacity_pp':A,'oracle':score+A,'half_weight':score+A/2,'needed_capacity_frac':(60-score)/A if A else None}
print(json.dumps(out,indent=2))
