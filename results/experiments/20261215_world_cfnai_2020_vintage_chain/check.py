import sys,re,hashlib,json,calendar
from pathlib import Path
from datetime import datetime,time,timezone
from zoneinfo import ZoneInfo
from decimal import Decimal
d=Path(sys.argv[1]); daypat=r'('+'|'.join(calendar.month_name[1:])+r')\s+\d{1,2},\s+20\d{2}'
num=r'[+\-−]?\d+\.\d{2}'
rows=[]
for i in range(1,13):
 f=d/f'{i:02}.txt'; p=d/f'{i:02}.pdf'; raw=f.read_text()
 head=raw.split('\n')[:9]; date=re.search(daypat,'\n'.join(head)).group()
 assert any('8:30 am Eastern Time' in v for v in head)
 t=datetime.strptime(date,'%B %d, %Y')
 assert t.year==2020 and t.month==i
 current=re.search(r'\bCurrent\s+('+num+r')\s+('+num+r')\s+',raw)
 previous=re.search(r'\bPrevious\s+N/A\s+('+num+r')\s+',raw)
 assert current and previous and current.start()<previous.start()
 x,b=[Decimal(v.replace('−','-')) for v in current.groups()]
 c=Decimal(previous.group(1).replace('−','-'))
 utc=t.replace(hour=8,minute=30,tzinfo=ZoneInfo('America/New_York')).astimezone(timezone.utc)
 rows.append((t.date().isoformat(),utc.strftime('%H:%M'),x,b,c,hashlib.sha256(p.read_bytes()).hexdigest()))
assert all(pr[2]==v[4] for pr,v in zip(rows,rows[1:]))
out=dict(n=len(rows),revision_nonzero=sum(b!=c for _,_,x,b,c,_ in rows),
 opposite_change_nonzero=[], prior_level_crosses_zero=[], releases=[])
for d,utc,x,b,c,sha in rows:
 if (x-b)*(x-c)<0:out['opposite_change_nonzero'].append(dict(release=d,within=str(x-b),first=str(x-c),revision=str(b-c)))
 if b*c<0:out['prior_level_crosses_zero'].append(dict(release=d,first=str(c),revised=str(b)))
 out['releases'].append(dict(release=d,scheduled_utc=utc,pdf_sha256=sha,revision=str(b-c)))
out['strict_oppositions']=sum((x-b)*(b-c)<0 for _,_,x,b,c,_ in rows)
out['issue_lag_after_month_end_days']=[]
for d,tm,x,b,c,sha in rows:
 dt=datetime.fromisoformat(d).date()
 out['issue_lag_after_month_end_days'].append((dt-dt.replace(day=1)).days+1)

out['zero_compressed_total']=sum(x==c for _,_,x,b,c,_ in rows)
out['level_correction_max']=str(max(abs(b-c) for _,_,x,b,c,_ in rows))
out['releases_with_cutoff_revision_at_zero']=sum((c<=0)!=(b<=0) for _,_,x,b,c,_ in rows)
print(json.dumps(out,indent=2))
