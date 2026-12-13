from datetime import datetime,timezone,timedelta
from zoneinfo import ZoneInfo
dates=["2019-10-02","2019-10-28","2019-11-04","2021-03-15","2021-03-29"]
UTC=timezone.utc
EU=ZoneInfo("Europe/Berlin")
US=ZoneInfo("America/New_York")
def at(d,h,m,zone):
    return datetime.fromisoformat(d).replace(hour=h,minute=m,tzinfo=zone).astimezone(UTC)
for d,expect in zip(dates,(6,5,6,5,6)):
    eu=at(d,8,0,EU); us=at(d,8,0,US)
    fixed_eu=at(d,8,0,timezone(timedelta(hours=1)))
    fixed_us=at(d,8,0,timezone(timedelta(hours=-5)))
    assert (us-eu).total_seconds()/3600==expect
    print(d,eu.strftime("%H:%M"),us.strftime("%H:%M"),
          at(d,9,0,EU).strftime("%H:%M"),at(d,14,30,US).strftime("%H:%M"),
          expect,fixed_eu.strftime("%H:%M"),fixed_us.strftime("%H:%M"))
