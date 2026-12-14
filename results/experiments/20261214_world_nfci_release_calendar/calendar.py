from collections import Counter
import csv
from datetime import datetime, date, time, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
import sys
r=list(csv.DictReader(Path(sys.argv[1]).open(newline='')))
d=[date.fromisoformat(x['release_date']) for x in r]
assert len(d)==52 and len(set(d))==52 and all(t.year==2020 for t in d)
nominal={date(2020,1,1)+timedelta(days=7*j) for j in range(53)}
assert all(t.weekday() in (2,3) for t in d)
shift={t-timedelta(days=t.weekday()-2) for t in d}
zones=Counter(); gap=Counter()
for t in d:
 ny=datetime.combine(t,time(8,30),ZoneInfo("America/New_York"))
 utc=ny.astimezone(timezone.utc)
 friday=t-timedelta(days=(t.weekday()-4)%7)
 zones[utc.strftime('%H:%M')]+=1
 gap[(t-friday).days]+=1
print({'actual_dates':len(d),'by_utc_slot':dict(zones),'friday_to_release_date':dict(gap),
       'missing_nominal_weeks':sorted(map(str,nominal-shift)),
       'thursday_shifts':[str(t) for t in d if t.weekday()==3]})
