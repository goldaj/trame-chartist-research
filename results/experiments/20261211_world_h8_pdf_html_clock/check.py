from decimal import Decimal as D
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
import json
a = zip(('10893.9','10890.7','10831.9'),('15211.1','15294.5','15356.6'))
b = zip(('10895.3','10892.0','10838.8'),('15211.5','15294.5','15363.6'))
rows = [[str(D(d)-D(c)) for c,d in zip(x,y)] for x,y in zip(a,b)]
assert rows == [['1.4','0.4'],['1.3','0.0'],['6.9','7.0']]
release = datetime(2020,5,29,16,15,tzinfo=ZoneInfo('America/New_York')).astimezone(timezone.utc)
assert release.isoformat() == '2020-05-29T20:15:00+00:00'
print(json.dumps({'revisions':rows,'scheduled_release':release.isoformat(),'fit':False}))
