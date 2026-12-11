from datetime import datetime, timezone
from zoneinfo import ZoneInfo
editions=['2020-04-16','2020-10-29','2020-11-03','2020-11-24','2020-11-25','2020-12-24','2020-12-31']
for d in editions:
    local = datetime.fromisoformat(d+'T11:30:00').replace(tzinfo=ZoneInfo('America/New_York'))
    alt = datetime.fromisoformat(d+'T10:30:00').replace(tzinfo=ZoneInfo('America/Chicago'))
    assert local==alt
    print(d,local.strftime('%a'),local.astimezone(timezone.utc).isoformat())