from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
z=ZoneInfo('America/New_York')
for d,h in ((datetime(2021,3,14),23),(datetime(2021,11,7),25)):
    a=d.replace(tzinfo=z).astimezone(timezone.utc)
    b=(d+timedelta(days=1)).replace(tzinfo=z).astimezone(timezone.utc)
    tags=[(a+timedelta(hours=i)).astimezone(z).strftime('%H:%M %Z') for i in range(h)]
    assert int((b-a).total_seconds())==h*3600
    print(d.date(),h,[v for v in tags if v.startswith(('01:','02:'))])
