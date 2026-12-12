from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo
from decimal import Decimal
UTC=timezone.utc
ET=ZoneInfo("America/New_York")
EDT=timezone(timedelta(hours=-4))
dates=[(2019,12,11),(2020,12,16),(2021,12,15)]
for margin in (0,1):
    h1=d1=0
    for d in dates:
        early=datetime(*d,14,tzinfo=EDT).astimezone(UTC)+timedelta(hours=margin)
        correct=datetime(*d,14,tzinfo=ET).astimezone(UTC)+timedelta(hours=margin)
        assert correct-early==timedelta(hours=1)
        origin=datetime(*d,0,tzinfo=UTC)
        absolute=[origin+timedelta(hours=i) for i in range(49)]
        h1+=sum(early<=x<correct for x in absolute)
        d1+=sum(early<=x<correct and x.hour==0 for x in absolute)
        assert Decimal("2.5")-Decimal("2.0")==Decimal("0.5")
    print(margin,h1,d1)
