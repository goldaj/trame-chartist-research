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
weeks = {}
for d in days:
 w=d-timedelta(days=d.weekday())
 weeks.setdefault(w,[]).append(d)
first, stop=date(2017,1,2),date(2021,12,27)
allw=[first+timedelta(days=k) for k in range(0,(stop-first).days+1,7)]
out=dict(checksum_pre2022_dates=hashlib.sha256('\n'.join(map(str,days)).encode()).hexdigest(),n=len(days),wed=sum(d.weekday()==2 for d in days),thu=sum(d.weekday()==3 for d in days),other=[str(d) for d in days if d.weekday() not in (2,3)],utc_hours=dict(Counter(utc(d).strftime('%H:%M') for d in days)), duplicate_weeks={str(k):list(map(str,v)) for k,v in weeks.items() if len(v)>1}, missing_weeks=[str(w) for w in allw if w not in weeks], by_year={})
for yr in range(2017,2022):
 a=[d for d in days if d.year==yr];out['by_year'][yr]=dict(n=len(a),wed=sum(d.weekday()==2 for d in a),thu=sum(d.weekday()==3 for d in a))
print(json.dumps(out,indent=2))
