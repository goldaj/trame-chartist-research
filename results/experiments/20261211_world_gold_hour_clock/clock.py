from datetime import datetime
from zoneinfo import ZoneInfo
import json
a=ZoneInfo("America/New_York");u=ZoneInfo("UTC")
out={}
for d in ("2021-03-12","2021-03-15"):
 close=datetime.fromisoformat(d+"T17:00:00").replace(tzinfo=a).astimezone(u)
 start_next=datetime.fromisoformat(d+"T18:00:00").replace(tzinfo=a).astimezone(u)
 out[d]={"regular_daily_end_utc":close.isoformat(),"daily_maintenance_end_utc_before_weekend_rules":start_next.isoformat(),
 "hours_from_session_end_to_utc_midnight":24-close.hour}
assert out["2021-03-12"]["hours_from_session_end_to_utc_midnight"]==2
assert out["2021-03-15"]["hours_from_session_end_to_utc_midnight"]==3
print(json.dumps(out,indent=2))
