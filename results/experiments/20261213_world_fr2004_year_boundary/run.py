import json
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
est=ZoneInfo('America/New_York')
cut=datetime(2022,1,1,tzinfo=timezone.utc)
observed_midnight=datetime(2021,12,29,tzinfo=timezone.utc)
plus_one=datetime(2021,12,30,16,15,tzinfo=est)
printed=datetime(2022,1,6,16,15,tzinfo=est)
assert observed_midnight<plus_one<cut<printed
ans={'public_utc_printed':printed.astimezone(timezone.utc).isoformat(),
 'advance_observation_midnight_hours':(printed-observed_midnight).total_seconds()/3600,
 'advance_following_thursday_hours':(printed-plus_one).total_seconds()/3600,
 'pre_2022_eligible':printed<cut}
assert ans['advance_following_thursday_hours']==168
print(json.dumps(ans,sort_keys=True))
