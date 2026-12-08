"""Scenario only: scheduled Central Time with one-hour guard, rounded up."""
from datetime import datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo
def schedule(d):
    x=datetime.fromisoformat(d)
    nominal=datetime.combine(x.date(),time(9,30),ZoneInfo("America/Chicago")).astimezone(timezone.utc)
    guard=nominal+timedelta(hours=1)
    return nominal,guard.replace(minute=0,second=0,microsecond=0)+timedelta(hours=int(bool(guard.minute)))
if __name__=="__main__":
    assert schedule("2021-01-25")[1].hour==17
    assert schedule("2021-07-26")[1].hour==16
    for d in ("2020-12-28","2021-01-25","2021-07-26"):
        p,g=schedule(d)
        print(d,p.isoformat(),g.isoformat())
