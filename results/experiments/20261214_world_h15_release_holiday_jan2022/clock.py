from datetime import datetime,time,timedelta
from zoneinfo import ZoneInfo
for a,b in [('2021-02-15','2021-02-16'),('2021-12-24','2021-12-27'),('2021-12-31','2022-01-03')]:
 def at(d,h,m):return datetime.combine(datetime.fromisoformat(d),time(h,m),ZoneInfo('America/New_York')).astimezone(ZoneInfo('UTC'))
 assumed,scheduled=at(a,16,15),at(b,16,15)
 day0=datetime.combine(assumed.date()+timedelta(days=1),time(0),ZoneInfo('UTC'))
 day1=datetime.combine(scheduled.date()+timedelta(days=1),time(0),ZoneInfo('UTC'))
 print(a,assumed.isoformat(),scheduled.isoformat(),(scheduled-assumed).total_seconds()/3600,day0.isoformat(),day1.isoformat())
