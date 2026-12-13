from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
u=timezone.utc
revised=datetime(2020,3,13,tzinfo=u)
release=datetime(2020,4,1,8,30,tzinfo=ZoneInfo("America/New_York")).astimezone(u)
observed=datetime(2020,3,27,tzinfo=u)
daily=datetime(2020,4,2,tzinfo=u)
hourly=release.replace(minute=0)+timedelta(hours=1)
hours=lambda x,y:(x-y).total_seconds()/3600
assert hours(hourly,revised)==469 and hours(daily,revised)==480
assert hours(release,observed)==132.5
print(release, hourly, daily, hours(hourly,revised), hours(daily,revised), hours(release,observed))
