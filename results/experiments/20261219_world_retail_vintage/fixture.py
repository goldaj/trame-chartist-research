from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo
from decimal import Decimal as D

ny=ZoneInfo("America/New_York")
rows=[(10,15,".7",".9",12),(11,16,"1.7",".8",13),(12,15,".3","1.8",13)]
prev=None
for m,d,new,revision,expected in rows:
 pub=datetime(2021,m,d,8,30,tzinfo=ny).astimezone(timezone.utc)
 assert pub.hour==expected
 h1=pub.replace(minute=0)+timedelta(hours=1)
 d1=pub.replace(hour=0,minute=0)+timedelta(days=1)
 assert pub<h1<d1
 print(pub.isoformat(), h1.isoformat(), d1.isoformat(),
       D(new)-D(revision), D(new)-prev if prev is not None else "non apparié")
 prev=D(new)
