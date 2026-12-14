from datetime import datetime, date, time, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path
from io import TextIOWrapper
from collections import Counter
import csv, zipfile, json, hashlib, sys
f=Path(sys.argv[1]); sha=hashlib.sha256(f.read_bytes()).hexdigest()
assert sha=='38efbafce27f0e15df0006cc413cc02a68a18cada4f3b99e9afd42e17dd2ff2c'
EST=timezone(timedelta(hours=-5));NY=ZoneInfo('America/New_York')
start=int(datetime(2020,1,1,tzinfo=timezone.utc).timestamp());stop=int(datetime(2021,1,1,tzinfo=timezone.utc).timestamp())
minutes=set();prev=-1;excluded=0;seen={};duplicates=0;reversals=0;maxnew=-1
with zipfile.ZipFile(f) as z:
 assert z.testzip() is None
 names=[n for n in z.namelist() if n.endswith('.csv')];assert len(names)==1
 with z.open(names[0]) as r:
  for row in csv.reader(TextIOWrapper(r),delimiter=';'):
   assert len(row)==6
   t=int(datetime.strptime(row[0],'%Y%m%d %H%M%S').replace(tzinfo=EST).timestamp())
   assert t%60==0
   reversals+=int(t<prev)
   prev=t
   if t in seen:
    assert tuple(row[1:])==seen[t];duplicates+=1;continue
   assert t>maxnew
   maxnew=t;seen[t]=tuple(row[1:])
   if start<=t<stop:minutes.add(t)
   else:excluded+=1
hist=Counter(t//3600 for t in minutes);hours=sorted(hist);full={h for h,n in hist.items() if n==60}
seq12={h for h in hours if all(h+k in full for k in range(-10,2))}
weekdays=[date(2020,1,1)+timedelta(days=k) for k in range(366) if (date(2020,1,1)+timedelta(days=k)).weekday()<5]
anchors=[int(datetime.combine(d,time(16),tzinfo=NY).timestamp()) for d in weekdays]
fixed=[int(datetime.combine(d,time(21),tzinfo=timezone.utc).timestamp()) for d in weekdays]
def valid(t):return all(t-i*60 in minutes for i in range(1,6))
both=[valid(a) and valid(b) for a,b in zip(anchors,anchors[1:])]
both24=[good for k,good in enumerate(both) if (weekdays[k+1]-weekdays[k]).days==1]
print(json.dumps(dict(sha256=sha,duplicates=duplicates,reversals=reversals,minutes=len(minutes),excluded=excluded,hours_any=len(hours),hours_full=len(full),
  observed_pairs=len(hours)-1,one_hour_pairs=sum(b-a==1 for a,b in zip(hours,hours[1:])),exact_windows12=len(seq12),
  d1_weekdays=len(weekdays),d1_available=sum(map(valid,anchors)),d1_fixed21_available=sum(map(valid,fixed)),
  different_cut=sum(a!=b for a,b in zip(anchors,fixed)),different_cut_both_observable=sum(a!=b and valid(a) and valid(b) for a,b in zip(anchors,fixed)),
  fixed_ny_mask_disagreement=sum(valid(a)!=valid(b) for a,b in zip(anchors,fixed)),
  d1_eligible=sum(both),d1_pairs=len(both),d1_consecutive_days=sum(both24),d1_consecutive_pairs=len(both24))))
